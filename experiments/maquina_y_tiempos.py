"""
maquina_y_tiempos.py — la máquina y el tiempo de pared, para declararlos

Texto para Code 23, punto 4 (Opus 5.5, 4 nov 2026). Lo usan los drivers de los
puntos 2 y 3, que miden lo suyo y declaran **en qué máquina** lo midieron. No
mide nada del modelo y no toca `services/` ni `iap_chatroom/`.

**Por qué existe separado:** el punto 4 pide el tiempo de pared por W (y por λ),
el total, y la máquina, para los dos drivers. Tenerlo en un solo lugar evita que
cada driver escriba su propia versión de "qué máquina es ésta" y que las dos
digan cosas distintas.

**No paraleliza nada** (texto 23, punto 4: *"No paralelices nada todavía: sólo
medí y declaralo"*). `nproc` se reporta porque es parte de la máquina, no porque
se use.

Uso:

    from maquina_y_tiempos import maquina, Reloj
    rel = Reloj()
    with rel.tramo("enumerar", w_sha=sha, lam=0.0):
        ...
    salida["tiempos"] = rel.resumen()
    salida["maquina"] = maquina()

`resumen()` da cada tramo con su `segundos` y su `fraccion_del_total`, donde el
total es el del **driver** (desde que se creó el `Reloj` hasta que se pide el
resumen), no la suma de los tramos: la diferencia entre los dos es el tiempo que
el driver pasó fuera de los tramos, y se declara como `fuera_de_los_tramos`.
"""

from __future__ import annotations

import os
import platform
import subprocess
import sys
import time
from contextlib import contextmanager


def _cmd(args: list[str]) -> str:
    """La salida de un comando, o `""` si no está. No falla el driver."""
    try:
        return subprocess.run(args, capture_output=True, text=True,
                              timeout=20).stdout.strip()
    except Exception:
        return ""


def maquina() -> dict:
    """
    Qué máquina es ésta: núcleos, CPU, memoria, Python y numpy.

    Los valores salen de `nproc`, `lscpu`, `/proc/meminfo` y de los propios
    módulos. Lo que no se puede leer queda en `""` o `None`, no se inventa.
    """
    lscpu = _cmd(["lscpu"])
    modelo, flags = "", ""
    for linea in lscpu.splitlines():
        if linea.lower().startswith("model name"):
            modelo = linea.split(":", 1)[1].strip()
        elif linea.lower().startswith("flags") and not flags:
            flags = "si" if "avx2" in linea.lower() else "sin avx2"
    mem_kb = None
    try:
        with open("/proc/meminfo", encoding="utf-8") as fh:
            for linea in fh:
                if linea.startswith("MemTotal:"):
                    mem_kb = int(linea.split()[1])
                    break
    except Exception:
        pass
    try:
        import numpy as np
        numpy_v = np.__version__
    except Exception:
        numpy_v = None
    return {
        "nproc": _cmd(["nproc"]),
        "cpu_count_os": os.cpu_count(),
        "cpu_modelo": modelo,
        "avx2": flags,
        "memoria_total_GiB": (round(mem_kb / 1024 / 1024, 2)
                              if mem_kb else None),
        "python": sys.version.split()[0],
        "numpy": numpy_v,
        "plataforma": platform.platform(),
        "paralelizado": False,
    }


class Reloj:
    """
    Los tramos de un driver, con su tiempo de pared.

    `time.perf_counter()` y no `time.process_time()`: lo que el punto 4 pide es
    tiempo de **pared**, que es el que incluye lo que la máquina hace además.
    """

    def __init__(self) -> None:
        self.t0 = time.perf_counter()
        self.tramos: list = []

    @contextmanager
    def tramo(self, nombre: str, **etiquetas):
        t = time.perf_counter()
        try:
            yield
        finally:
            self.tramos.append({"tramo": nombre,
                                "segundos": time.perf_counter() - t,
                                **etiquetas})

    def resumen(self) -> dict:
        total = time.perf_counter() - self.t0
        suma = sum(t["segundos"] for t in self.tramos)
        por_nombre: dict = {}
        for t in self.tramos:
            d = por_nombre.setdefault(t["tramo"], {"n": 0, "segundos": 0.0})
            d["n"] += 1
            d["segundos"] += t["segundos"]
        for d in por_nombre.values():
            d["fraccion_del_total"] = d["segundos"] / total if total else None
        return {
            "total_del_driver_s": total,
            "suma_de_los_tramos_s": suma,
            "fuera_de_los_tramos_s": total - suma,
            "por_nombre": por_nombre,
            "tramos": [{**t,
                        "fraccion_del_total": (t["segundos"] / total
                                               if total else None)}
                       for t in self.tramos],
        }
