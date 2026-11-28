// SPDX-FileCopyrightText: Copyright 2024 shadPS4 Emulator Project
// SPDX-License-Identifier: GPL-2.0-or-later

#include <unordered_map>
#include "common/assert.h"
#include "common/recursive_lock.h"

namespace Common::Detail {

struct RecursiveLockState {
    RecursiveLockType type;
    int count;
};

struct RecursiveLockEntry {
    void* mutex;
    RecursiveLockType type;
    int count;
};

struct RecursiveLockTable {
    static constexpr size_t kInlineCapacity = 16;

    RecursiveLockEntry entries[kInlineCapacity]{};
    size_t size = 0;
    std::unordered_map<void*, RecursiveLockState>* overflow = nullptr;

    ~RecursiveLockTable() {
        delete overflow;
    }
};

thread_local RecursiveLockTable g_recursive_locks;

bool IncrementRecursiveLock(void* mutex, RecursiveLockType type) {
    auto& table = g_recursive_locks;
    if (table.size == 0 && table.overflow == nullptr) [[likely]] {
        table.entries[0] = {mutex, type, 1};
        table.size = 1;
        return true;
    }
    for (size_t i = 0; i < table.size; ++i) {
        if (table.entries[i].mutex == mutex) {
            ASSERT(table.entries[i].type == type);
            return table.entries[i].count++ == 0;
        }
    }
    if (table.overflow != nullptr) {
        if (const auto it = table.overflow->find(mutex); it != table.overflow->end()) {
            ASSERT(it->second.type == type);
            return it->second.count++ == 0;
        }
    }
    if (table.size < RecursiveLockTable::kInlineCapacity) [[likely]] {
        table.entries[table.size++] = {mutex, type, 1};
        return true;
    }
    if (table.overflow == nullptr) {
        table.overflow = new std::unordered_map<void*, RecursiveLockState>();
    }
    auto& state = (*table.overflow)[mutex];
    if (state.count == 0) {
        ASSERT(state.type == RecursiveLockType::None);
        state.type = type;
    }
    ASSERT(state.type == type);
    return state.count++ == 0;
}

bool DecrementRecursiveLock(void* mutex, RecursiveLockType type) {
    auto& table = g_recursive_locks;
    if (table.size == 1 && table.entries[0].mutex == mutex) [[likely]] {
        ASSERT(table.entries[0].type == type && table.entries[0].count > 0);
        if (--table.entries[0].count == 0) {
            table.size = 0;
            return true;
        }
        return false;
    }
    for (size_t i = 0; i < table.size; ++i) {
        if (table.entries[i].mutex == mutex) {
            ASSERT(table.entries[i].type == type && table.entries[i].count > 0);
            if (--table.entries[i].count == 0) {
                table.entries[i] = table.entries[--table.size];
                return true;
            }
            return false;
        }
    }
    ASSERT(table.overflow != nullptr);
    auto& state = (*table.overflow)[mutex];
    ASSERT(state.type == type && state.count > 0);
    if (--state.count == 0) {
        table.overflow->erase(mutex);
        return true;
    }
    return false;
}

} // namespace Common::Detail
