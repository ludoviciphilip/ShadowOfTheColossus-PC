#!/usr/bin/env bash
# sotc (Linux): reproducible A/B attract-demo benchmark across Linux tuning presets.
# Runs tools/sotc_play.py against out/bb-probe and prints a summary table with avg/min FPS,
# median frame time (p50), >50 ms frames, worst frame, draw busy time, PC memory, and affinity.
# Usage:
#   bash tools/linux_bench_ab.sh [preset ...]
# Presets:
#   baseline pc_memory pc_memory_3gb pc_memory_preimport pin1 pin2 pin3 no_protect_fast
#   wait_marker no_rec_spin vis_direct
# Environment:
#   SOTC_GAME_DIR   game dump directory (auto-read from user/launcher_settings.json if unset)
#   BENCH_SECONDS   seconds per run (default 140)
#   BENCH_MODES     sotc_modes.py modes (default fps60,af16)
set -euo pipefail
cd "$(dirname "$0")/.."
source tools/bench_common.sh

if [[ -z ${SOTC_GAME_DIR:-} ]] && [[ -f user/launcher_settings.json ]]; then
    SOTC_GAME_DIR=$($PY -c "import json; print(json.load(open('user/launcher_settings.json')).get('game_dir', ''))")
fi
G=${SOTC_GAME_DIR:-"$HOME/Projects/CUSA08809"}
[[ -d "$G" ]] || { echo "Game dir not found: $G (set SOTC_GAME_DIR)" >&2; exit 1; }

SECONDS_TOTAL=${BENCH_SECONDS:-140}
MODES=${BENCH_MODES:-fps60,af16}

$PY scripts/sotc_modes.py "$G" --out out --modes "$MODES" --cvars "$BENCH_CVARS" >/dev/null
cp out/patches.bin out/bench.patches
cp out/cmdline.bin out/bench.cmdline
bench_env "$MODES"

if (($# > 0)); then
    PRESETS=("$@")
else
    PRESETS=(baseline pc_memory_3gb pin2 pin3 no_protect_fast)
fi

preset_env() {
    case "$1" in
        baseline)
            echo "" ;;
        pc_memory)
            echo "SOTC_PC_MEMORY=1 SOTC_TEX_DIRECT=1 SOTC_TEX_GATHER=1" ;;
        pc_memory_3gb)
            echo "SOTC_PC_MEMORY=1 SOTC_PC_MEMORY_MAX_MB=3072 SOTC_TEX_DIRECT=1 SOTC_TEX_GATHER=1" ;;
        pc_memory_preimport)
            echo "SOTC_PC_MEMORY=1 SOTC_PC_MEMORY_PREIMPORT=1 SOTC_TEX_DIRECT=1 SOTC_TEX_GATHER=1" ;;
        pin1)
            echo "SOTC_PIN=1" ;;
        pin2)
            echo "SOTC_PIN=2" ;;
        pin3)
            echo "SOTC_PIN=3" ;;
        no_protect_fast)
            echo "SOTC_PROTECT_FAST=0" ;;
        wait_marker)
            echo "SOTC_WAIT_MARKER=2" ;;
        no_rec_spin)
            echo "SOTC_REC_SPIN_US=0" ;;
        vis_direct)
            echo "SOTC_PC_MEMORY=1 SOTC_VIS_DIRECT=1 SOTC_VIS_DIRECT_ORDER=1" ;;
        *)
            echo "Unknown preset: $1" >&2; return 1 ;;
    esac
}

echo "Linux A/B attract benchmark: game=$G duration=${SECONDS_TOTAL}s modes=$MODES"
printf '%-18s | %-8s | %-7s | %-7s | %-6s | %-8s | %-7s | %s\n' \
    "Preset" "Avg FPS" "Min FPS" "p50 ms" ">50ms" "Worst ms" "Draw ms" "Notes"
printf '%-18s-+-%-8s-+-%-7s-+-%-7s-+-%-6s-+-%-8s-+-%-7s-+-%s\n' \
    "------------------" "--------" "-------" "-------" "------" "--------" "-------" "--------------------"

for preset in "${PRESETS[@]}"; do
    extra_str=$(preset_env "$preset")
    extra_args=()
    for kv in $extra_str; do
        extra_args+=(--env "$kv")
    done
    log="out/bench_${preset}.log"
    rm -f "$log"
    SOTC_GAME_DIR="$G" timeout $((SECONDS_TOTAL + 120)) $PY tools/sotc_play.py "$SECONDS_TOTAL" \
        --log "$log" --patches out/bench.patches --cmdline out/bench.cmdline \
        --env BB_VBLANK_HZ=120 --env SOTC_FPS=1 "${BENCH_ENV[@]}" "${extra_args[@]}" >/dev/null 2>&1 || true

    stats=$($PY - "$log" <<'PYEOF'
import re, statistics, sys

text = open(sys.argv[1], errors='replace').read()
pending_frame = None
windows = []
draw_busy = []

for line in text.splitlines():
    fm = re.search(r'SOTC FRAMES\s+p50\s+([0-9.]+)\s+ms,\s+p99\s+([0-9.]+)\s+ms.*?worst\s+([0-9.]+)\s+ms.*?>50 ms:\s+(\d+)', line)
    if fm:
        pending_frame = (float(fm.group(1)), float(fm.group(3)), int(fm.group(4)))
        continue
    sm = re.search(r'SOTC FPS\s+([0-9.]+)\s+at\s+([0-9.]+)s', line)
    if sm:
        fps, t = float(sm.group(1)), float(sm.group(2))
        windows.append((t, fps, pending_frame))
        pending_frame = None
        continue
    tm = re.search(r'threads per frame.*?draw busy\s+([0-9.]+)\s+ms', line)
    if tm:
        draw_busy.append(float(tm.group(1)))

gp = [w for w in windows if w[0] >= 60.0]
used = gp if gp else windows
fps_vals = [w[1] for w in used]
p50_vals = [w[2][0] for w in used if w[2] is not None]
worst_vals = [w[2][1] for w in used if w[2] is not None]
over50_vals = [w[2][2] for w in used if w[2] is not None]

avg_fps = f"{sum(fps_vals)/len(fps_vals):.2f}" if fps_vals else "n/a"
min_fps = f"{min(fps_vals):.1f}" if fps_vals else "n/a"
p50_s = f"{statistics.median(p50_vals):.1f}" if p50_vals else "n/a"
over50_s = str(sum(over50_vals)) if over50_vals else "n/a"
worst_s = f"{max(worst_vals):.1f}" if worst_vals else "n/a"
draw_s = f"{sum(draw_busy)/len(draw_busy):.2f}" if draw_busy else "n/a"

notes = []
if "Memory tracking method: userfaultfd" in text:
    notes.append("uffd")
elif "Memory tracking method: signals" in text:
    notes.append("sigsegv")
m_lock = re.search(r'SOTC memory lock: .*?readers waited (\d+ times, [0-9.]+ ms)', text)
if m_lock:
    notes.append(f"lock rd {m_lock.group(1)}")
m_pc = re.search(r'SOTC PC memory: ([^\n]+)', text)
if m_pc:
    notes.append(m_pc.group(1)[:48])
m_ev = re.findall(r'SOTC PC memory: evicted [^\n]+', text)
if m_ev:
    notes.append(m_ev[-1].replace('SOTC PC memory: ', ''))
m_pin = re.search(r'Runtime: thread placement[^\n]+', text)
if m_pin:
    notes.append(m_pin.group(0).replace('Runtime: ', '')[:52])

print(f"{avg_fps}|{min_fps}|{p50_s}|{over50_s}|{worst_s}|{draw_s}|{'; '.join(notes)}")
PYEOF
)
    IFS='|' read -r avg_fps min_fps p50_ms over50 worst_ms draw_ms notes <<< "$stats"
    printf '%-18s | %-8s | %-7s | %-7s | %-6s | %-8s | %-7s | %s\n' \
        "$preset" "$avg_fps" "$min_fps" "$p50_ms" "$over50" "$worst_ms" "$draw_ms" "$notes"
done
