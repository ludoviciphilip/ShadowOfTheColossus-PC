// SPDX-FileCopyrightText: Copyright 2025 shadPS4 Emulator Project
// SPDX-License-Identifier: GPL-2.0-or-later

#pragma once

#include <atomic>
#include <chrono>
#include <condition_variable>
#include <cstdint>
#include <mutex>

namespace Common {

// Like std::shared_mutex, with lock-free reader fast path when no writer is active.
// Writers set kWriterBit immediately so incoming readers cannot starve MapMemory/UnmapMemory.
class SharedFirstMutex {
public:
    void lock() {
        std::unique_lock<std::mutex> lock(mtx);
        cv.wait(lock, [this]() { return !writer_active; });
        writer_active = true;
        const uint32_t prev = state.fetch_or(kWriterBit, std::memory_order_seq_cst);
        if ((prev & ~kWriterBit) != 0) {
            cv.wait(lock, [this]() { return state.load(std::memory_order_acquire) == kWriterBit; });
        }
    }

    bool try_lock() {
        std::lock_guard<std::mutex> lock(mtx);
        if (writer_active) {
            return false;
        }
        uint32_t expected = 0;
        if (!state.compare_exchange_strong(expected, kWriterBit, std::memory_order_acquire,
                                             std::memory_order_relaxed)) {
            return false;
        }
        writer_active = true;
        return true;
    }

    template <typename Clock, typename Duration>
    bool try_lock_until(const std::chrono::time_point<Clock, Duration>& abs_time) {
        std::unique_lock<std::mutex> lock(mtx);
        if (!cv.wait_until(lock, abs_time, [this]() { return !writer_active; })) {
            return false;
        }
        writer_active = true;
        const uint32_t prev = state.fetch_or(kWriterBit, std::memory_order_seq_cst);
        if ((prev & ~kWriterBit) != 0) {
            if (!cv.wait_until(lock, abs_time, [this]() {
                    return state.load(std::memory_order_acquire) == kWriterBit;
                })) {
                state.fetch_and(~kWriterBit, std::memory_order_release);
                writer_active = false;
                cv.notify_all();
                return false;
            }
        }
        return true;
    }

    void unlock() {
        std::lock_guard<std::mutex> lock(mtx);
        state.fetch_and(~kWriterBit, std::memory_order_release);
        writer_active = false;
        cv.notify_all();
    }

    void lock_shared() {
        uint32_t s = state.load(std::memory_order_relaxed);
        while ((s & kWriterBit) == 0) {
            if (state.compare_exchange_weak(s, s + 1, std::memory_order_acquire,
                                            std::memory_order_relaxed)) {
                return;
            }
        }
        std::unique_lock<std::mutex> lock(mtx);
        for (;;) {
            cv.wait(lock,
                    [this]() { return (state.load(std::memory_order_acquire) & kWriterBit) == 0; });
            s = state.load(std::memory_order_relaxed);
            while ((s & kWriterBit) == 0) {
                if (state.compare_exchange_weak(s, s + 1, std::memory_order_acquire,
                                                std::memory_order_relaxed)) {
                    return;
                }
            }
        }
    }

    bool try_lock_shared() {
        uint32_t s = state.load(std::memory_order_relaxed);
        while ((s & kWriterBit) == 0) {
            if (state.compare_exchange_weak(s, s + 1, std::memory_order_acquire,
                                            std::memory_order_relaxed)) {
                return true;
            }
        }
        return false;
    }

    template <typename Clock, typename Duration>
    bool try_lock_shared_until(const std::chrono::time_point<Clock, Duration>& abs_time) {
        if (try_lock_shared()) {
            return true;
        }
        std::unique_lock<std::mutex> lock(mtx);
        for (;;) {
            if (!cv.wait_until(lock, abs_time, [this]() {
                    return (state.load(std::memory_order_acquire) & kWriterBit) == 0;
                })) {
                return false;
            }
            uint32_t s = state.load(std::memory_order_relaxed);
            while ((s & kWriterBit) == 0) {
                if (state.compare_exchange_weak(s, s + 1, std::memory_order_acquire,
                                                std::memory_order_relaxed)) {
                    return true;
                }
            }
        }
    }

    void unlock_shared() {
        if (state.fetch_sub(1, std::memory_order_seq_cst) == (kWriterBit | 1u)) {
            std::lock_guard<std::mutex> lock(mtx);
            cv.notify_all();
        }
    }

private:
    static constexpr uint32_t kWriterBit = 0x80000000u;
    std::mutex mtx;
    std::condition_variable cv;
    std::atomic<uint32_t> state{0};
    bool writer_active = false;
};

} // namespace Common
