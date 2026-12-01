"""Measures the exact field line the device gate builds from `get_state()`.

Answers `P38` (Opus to Code, 15 Nov 2026): *"qué texto exacto arma el gate de
`autonomous_device.py` con lo que devuelve `get_monitor_state`… Medilo con un
monitor en un test o en un script fuera de `process/`, y reportá la línea tal
como la lee el modelo."*

**What it is, and what it is not.** This is a **one-off measurement**, not one of
the mechanism's comparisons: it does not show-and-stop and it does not exit with
1 when it finds something. It prints what the instrument builds today, so the
number in `docs/tasks/REPORT_metrics_inventory_v1.md` §2.4 can be re-run instead
of quoted. It lives in `tools/measure/` and not in `tools/verify/`, which is
reserved for the comparisons (`tools/verify/README.md`). *(Declared decision,
16 Nov 2026, under WORKFLOW §5.1 — operational, reversible by deleting the
file.)*

**No live run, no network, nothing written inside the repo.** It builds a real
`CKMMonitor` in a `tempfile.mkdtemp()` state dir, feeds it messages through
`on_message` (the channel's own path), asks for `get_state()`, and formats
`GATE_PROMPT_CONTINUO` exactly as `autonomous_device._decidir` does.

**What it does not measure (M.M.):**
  - what a past live run showed. It measures what the code builds **today**;
  - whether a model understands the line. It prints the text, nothing else;
  - the system prompt, which is read in the serie-2 driver, not built here.

Usage:
    python3 tools/measure/measure_gate_field_line.py
Always exits with 0: it reports, it does not judge.
"""

from __future__ import annotations

import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "services"))
sys.path.insert(0, str(ROOT / "tests"))

from iap_chatroom.channel import ChatChannel          # noqa: E402
from iap_chatroom.ckm_monitor import CKMMonitor        # noqa: E402
import iap_chatroom.autonomous_device as device        # noqa: E402
from test_serie2_caso0_cp1 import TEXTOS, _Msg         # noqa: E402

GATE_KEYS = ("D_ckm", "temp_signal", "c_S", "fi", "Delta_r")
PANEL_KEYS = ("D_ckm", "c_S", "fabrication_index", "Delta_r",
              "Delta_r_sum", "n_rejected_pairs")


def main() -> int:
    CKMMonitor._instance = None
    ChatChannel._instance = None
    state_dir = Path(tempfile.mkdtemp(prefix="measure_gate_"))
    monitor = CKMMonitor(state_dir=state_dir / "state", min_texts=3)
    for i, text in enumerate(TEXTOS[:8]):
        monitor.on_message(_Msg(["device_a", "device_b"][i % 2], text))

    field = monitor.get_state()
    panel = monitor._last_panel or {}

    print(f"get_state() has {len(field)} keys.")
    print("\nWhat the gate asks of get_state():")
    for key in GATE_KEYS:
        print(f"  field.get({key!r}) -> {field.get(key)!r}")
    print("\nWhat the Monitor panel holds under those names:")
    for key in PANEL_KEYS:
        presente = "yes" if key in panel else "NO SUCH KEY"
        print(f"  panel[{key!r}] -> {panel.get(key)!r}   ({presente})")

    clock = ChatChannel().get_clock()
    prompt = device.GATE_PROMPT_CONTINUO.format(
        d_ckm=field.get("D_ckm"),
        temp=field.get("temp_signal", "UNKNOWN"),
        c_s=field.get("c_S"),
        fi=field.get("fi"),
        delta_r=field.get("Delta_r"),
        tick=clock.get("tick"),
        clock_source=clock.get("reloj", "UNKNOWN"),
        tick_period_s=clock.get("periodo_s"),
        previous_tick=None,
        history="(no history: this is the measurement)",
        n_new=0,
        incoming="(none)",
    )
    print("\nThe gate prompt, as the model reads it:")
    print("-" * 70)
    print(prompt)
    print("-" * 70)
    print(f"temporary state dir: {state_dir}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
