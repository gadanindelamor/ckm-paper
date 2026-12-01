"""correr.py — corre las comparaciones que existen y deja un reporte fechado.

**Paso 1 del plan de construcción** (`docs/tasks/MECANISMO_texto34.md` §11), abierto
por `docs/tasks/TASK_mecanismo_v1.md` (13 nov 2026, E6 con el OK de delamor).
Escrito el 14 nov 2026 por Code.

### Qué hace

Corre, por cada *momento* de `MECANISMO_texto34.md` §7, las comparaciones de §5
que **ya existen como script**, y escribe
`docs/indice/REPORTE_mecanismo_<AAAAMMDD>T<HHMMSS>Z.md` con:

- la hora en UTC y GMT−3, el commit de `HEAD` y el momento que se corrió;
- **qué corrió**, con su código de salida y su duración;
- **qué no se comparó**, comparación por comparación, con la razón (M.M.);
- lo encontrado, con la salida entera de cada script que encontró algo.

El reporte **no lleva veredicto global**: tres listas, revisé / encontré / no
pude revisar, como el ARRANQUE del PROTOCOLO §2. Y la forma de reportar del
PROTOCOLO §10.8 (13 nov 2026): lo que sí, lo que no y lo que no sé.

### Oneshot: ningún reporte reescribe a otro

El nombre del reporte sale del reloj y **el archivo no tiene que existir**. Si
existe, la corrida **no arranca**: lo nombra y sale con 2. Es la regla (a) de
`iap_chatroom/run_dir.py`, aplicada a un archivo en lugar de a un directorio;
de ahí se importa `utc_stamp()`, para que el sello sea el mismo que el de
`process/`.

**Divergencia declarada contra §7**, que no se corrige en silencio: §7 escribe
el nombre con minutos (`<AAAAMMDD>T<HHMM>Z`). Con minutos, dos corridas
seguidas dentro del mismo minuto caen en el mismo archivo, y el criterio de
cierre del paso 1 es justamente *"dos corridas seguidas dejan dos archivos, y
ninguno reescribe al otro"*. Acá el sello lleva **segundos**. Que §7 se cambie
o no es de Opus: queda dicho en la BANDEJA.

### Qué NO hace (M.M.)

- **No corrige nada y no toca el repo**, salvo el reporte que agrega. Cada
  comparación muestra y se detiene (invariante I5 de la regla TRUST);
- **no sabe lo que nadie declaró**: una comparación que no está en
  `COMPARACIONES` no se corre y no se extraña. Las ocho que faltan están
  listadas con su razón, así que el reporte dice **qué no miró**; lo que no
  está en ninguna de las dos listas es la grieta del diseño (§7, M.M.);
- **no juzga si un hallazgo es real**: la ausencia declarada (un `.md` que dice
  "hoy no existe `.devcontainer/`") sale como hallazgo y es verdadera. Ese
  discernimiento es del lector;
- **no frena nada**. El gate de los vivos es el paso 9 y no está acá;
- **no corre pytest**, ni le pasa nada que no sea `tests/` (`CLAUDE.md`).

### Códigos de salida

- `0`: todas las que corrieron salieron con 0 — ninguna encontró nada;
- `1`: al menos una encontró algo (salió con 1);
- `2`: la corrida no arrancó (el reporte ya existía), o algún script salió con
  un código que no es 0 ni 1, que es "no pude revisar" y no "no encontré".

### Uso

    python3 tools/mecanismo/correr.py                      # todas las que existen
    python3 tools/mecanismo/correr.py --momento pre_push
    python3 tools/mecanismo/correr.py --solo 1,2
    python3 tools/mecanismo/correr.py --sin-reporte        # a stdout, sin escribir
"""

from __future__ import annotations

import argparse
import subprocess
import sys
import time
from dataclasses import dataclass, field
from datetime import datetime, timezone, timedelta
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
INDICE = RAIZ / "docs" / "indice"

sys.path.insert(0, str(RAIZ / "iap_chatroom"))
from run_dir import utc_stamp  # noqa: E402  (la raíz se agrega arriba)

GMT3 = timezone(timedelta(hours=-3))


@dataclass
class Comparacion:
    """Una de las doce comparaciones de `MECANISMO_texto34.md` §5.

    `cmd` en `None` quiere decir que **todavía no existe como script**: no se
    corre, y el reporte la lista en "no pude revisar" con `razon`.
    """

    numero: int
    compara: str
    momentos: tuple[str, ...]
    cmd: list[str] | None = None
    razon: str = ""
    # Resultado de la corrida, si corrió:
    codigo: int | None = field(default=None, init=False)
    salida: str = field(default="", init=False)
    segundos: float = field(default=0.0, init=False)


def comparaciones() -> list[Comparacion]:
    """Las doce de §5, en orden, con el estado de hoy (14 nov 2026).

    Las que faltan llevan la razón que §5 les pone, no una inventada acá.
    """
    v = "tools/verify"
    return [
        Comparacion(
            1, "las rutas que un .md cita, contra git ls-files y el filesystem",
            ("pre_push", "fase_c", "pre_tag"),
            cmd=["python3", f"{v}/verificar_rutas_en_md.py", "--vivos"],
        ),
        Comparacion(
            2, "cada cita archivo.py:N con su nombre al lado, contra el archivo de hoy",
            ("pre_push", "pre_tag"),
            cmd=["python3", f"{v}/verificar_citas_por_linea.py", "--vivos"],
        ),
        Comparacion(
            3, "qué .py escribe, borra o corre al importarse (P23)",
            ("pre_vivo", "pre_tag"),
            cmd=["python3", f"{v}/detectar_escritura_al_importar.py"],
        ),
        Comparacion(
            4, "dos árboles, ruta por ruta, por sha256",
            ("pre_tag",),
            razon="necesita dos árboles como argumento: no hay un default que "
                  "valga para todos los momentos. Se corre a mano, o la Fase D "
                  "le pasa el clon limpio (§8.3).",
        ),
        Comparacion(
            5, "lo que un docstring afirma del comportamiento, contra el código",
            ("al_tocar_py", "pre_tag"),
            cmd=["python3", f"{v}/verificar_docstring_comportamiento.py"],
        ),
        Comparacion(
            6, "una lista escrita en un .md, contra la lista que el código produce",
            ("pre_push", "pre_tag"),
            razon="falta; el caso que lo pide es ARCHIVOS_DE_ESTADO (§5).",
        ),
        Comparacion(
            7, "lo que el paper cita como verificable, contra el código o el JSON",
            ("pre_paper", "pre_tag"),
            cmd=["python3", f"{v}/verificar_afirmaciones.py"],
        ),
        Comparacion(
            8, "la versión citada de un documento, contra el archivo de número más alto",
            ("pre_push", "pre_tag"),
            cmd=["python3", f"{v}/verificar_version_citada.py", "--vivos"],
        ),
        Comparacion(
            9, "qué test lee un archivo que no está trackeado, contra git ls-files",
            ("pre_push", "pre_tag"),
            cmd=["python3", f"{v}/verificar_tests_sin_trackear.py"],
        ),
        Comparacion(
            10, "los .py que escriben con ruta fija, contra los drivers habilitados",
            ("pre_vivo", "pre_tag"),
            cmd=["python3", f"{v}/verificar_gate_vivos.py"],
        ),
        Comparacion(
            11, "un Pn de la BANDEJA, contra su respuesta en DECISIONES_opus.md",
            ("arranque",),
            razon="falta como script; hoy se hace a mano en el ARRANQUE "
                  "(PROTOCOLO §2 y §8).",
        ),
        Comparacion(
            12, "el repo público nuevo en frío, contra el mapa afirmación → comando",
            ("pre_tag",),
            cmd=["python3", "tools/mecanismo/prueba_en_frio.py"],
        ),
    ]


MOMENTOS = ("arranque", "pre_push", "pre_vivo", "pre_paper", "al_tocar_py",
            "fase_c", "pre_tag", "todas")


def corta(p: Path) -> str:
    """La ruta relativa a la raíz del repo, o la absoluta si está afuera.

    `Path.relative_to()` levanta `ValueError` cuando el destino no está debajo
    de la raíz, y eso pasa en el control plantado del paso 1, que apunta
    `INDICE` al scratchpad para no dejar un archivo falso en `docs/indice/`.
    Un mensaje no se cae por eso.
    """
    try:
        return str(p.relative_to(RAIZ))
    except ValueError:
        return str(p)


def commit_de_head() -> str:
    """El commit corto de `HEAD`, o `desconocido` si git no contesta."""
    try:
        salida = subprocess.run(["git", "rev-parse", "--short", "HEAD"],
                                cwd=RAIZ, capture_output=True, text=True,
                                timeout=20)
        return salida.stdout.strip() or "desconocido"
    except (OSError, subprocess.SubprocessError):
        return "desconocido"


def correr_una(c: Comparacion) -> None:
    """Corre la comparación y guarda su código, su salida y su duración."""
    assert c.cmd is not None
    arranque = time.monotonic()
    try:
        res = subprocess.run(c.cmd, cwd=RAIZ, capture_output=True, text=True,
                             timeout=900)
        c.codigo = res.returncode
        c.salida = (res.stdout + res.stderr).rstrip()
    except subprocess.TimeoutExpired:
        c.codigo = 124
        c.salida = "TIMEOUT a los 900 s: no se pudo revisar."
    except OSError as e:
        c.codigo = 125
        c.salida = f"no se pudo ejecutar: {e}"
    c.segundos = time.monotonic() - arranque


def escribir_reporte(elegidas: list[Comparacion], todas: list[Comparacion],
                     momento: str, stamp: str, commit: str) -> str:
    """Arma el texto del reporte. No lo escribe: lo devuelve."""
    ahora = datetime.now(timezone.utc)
    corrieron = [c for c in elegidas if c.codigo is not None]
    encontraron = [c for c in corrieron if c.codigo == 1]
    limpias = [c for c in corrieron if c.codigo == 0]
    rotas = [c for c in corrieron if c.codigo not in (0, 1)]
    sin_script = [c for c in todas if c.cmd is None]
    fuera_del_momento = [c for c in todas
                         if c.cmd is not None and c not in elegidas]

    L: list[str] = []
    L.append(f"# Reporte del mecanismo — {stamp}")
    L.append("")
    L.append(f"*{ahora.strftime('%Y-%m-%d, %H:%M:%S UTC')} / "
             f"{ahora.astimezone(GMT3).strftime('%H:%M:%S GMT−3')}, en `{commit}`. "
             f"Momento: `{momento}`. Lo escribe `tools/mecanismo/correr.py` "
             f"(paso 1, TASK_mecanismo_v1).*")
    L.append("")
    L.append("**Sin veredicto global** (PROTOCOLO §2): tres listas. Y la forma de "
             "reportar del §10.8: lo que sí, lo que no y lo que no sé.")
    L.append("")
    L.append("## Revisé")
    L.append("")
    if corrieron:
        L.append("| # | compara | código | segundos |")
        L.append("|---|---|---|---|")
        for c in corrieron:
            L.append(f"| {c.numero} | {c.compara} | `{c.codigo}` | {c.segundos:.2f} |")
    else:
        L.append("Ninguna comparación corrió en este momento.")
    L.append("")
    L.append(f"**{len(limpias)} salieron con 0** (no encontraron nada), "
             f"**{len(encontraron)} con 1** (encontraron algo), "
             f"**{len(rotas)} con otro código** (no se pudo revisar).")
    L.append("")
    L.append("## Encontré")
    L.append("")
    if not encontraron:
        L.append("Ninguna de las que corrieron encontró algo. **Eso no dice que el "
                 "repo esté bien:** dice que estas comparaciones no vieron nada. "
                 "Lo que no miraron está abajo.")
    for c in encontraron:
        L.append(f"### Comparación {c.numero} — {c.compara}")
        L.append("")
        L.append(f"`{' '.join(c.cmd or [])}` → salió con `1` en {c.segundos:.2f} s.")
        L.append("")
        L.append("```")
        L.append(c.salida or "(sin salida)")
        L.append("```")
        L.append("")
    L.append("## No pude revisar")
    L.append("")
    if rotas:
        L.append("**Corrieron y no contestaron lo que se les pide:**")
        L.append("")
        for c in rotas:
            L.append(f"- **{c.numero}** — salió con `{c.codigo}`:")
            L.append("")
            L.append("```")
            L.append(c.salida or "(sin salida)")
            L.append("```")
            L.append("")
    if fuera_del_momento:
        L.append(f"**Existen y no corren en `{momento}`** (§7 dice cuándo corre "
                 "cada una):")
        L.append("")
        for c in fuera_del_momento:
            L.append(f"- **{c.numero}** — {c.compara}. Corre en: "
                     f"{', '.join(c.momentos)}.")
        L.append("")
    L.append("**Todavía no existen como script** (§5), y por eso el mecanismo no "
             "las miró:")
    L.append("")
    for c in sin_script:
        L.append(f"- **{c.numero}** — {c.compara}. {c.razon}")
    L.append("")
    L.append("## Lo que este reporte no sabe (M.M.)")
    L.append("")
    L.append("Es lo que `MECANISMO_texto34.md` §7 declara, y no cambia por una "
             "corrida limpia:")
    L.append("")
    L.append("- si una afirmación es **pertinente** o **verdadera**: sólo se "
             "compara lo declarado con lo hecho;")
    L.append("- la **ausencia declarada**: un `.md` que dice \"hoy no existe "
             "`.devcontainer/`\" es verdadero y sale como roto. Ese "
             "discernimiento es del lector;")
    L.append("- lo que vive **fuera del repo** (la PC de delamor, `antropic/`);")
    L.append("- lo que un docstring dice sobre **por qué** hace algo;")
    L.append("- las **decisiones**: si están tomadas, por quién, y si siguen "
             "valiendo;")
    L.append("- lo que **nadie declaró**: una comparación que no está en las dos "
             "listas de arriba no existe para este reporte. **Esa es la grieta "
             "del diseño, y queda escrita.**")
    L.append("")
    return "\n".join(L) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description="Corre las comparaciones que existen "
                                             "y deja un reporte fechado.")
    ap.add_argument("--momento", default="todas", choices=MOMENTOS,
                    help="cuál de los momentos de MECANISMO §7 (default: todas)")
    ap.add_argument("--solo", default="",
                    help="números de comparación, separados por coma: --solo 1,2")
    ap.add_argument("--sin-reporte", action="store_true",
                    help="imprime a stdout y no escribe ningún archivo")
    args = ap.parse_args()

    todas = comparaciones()
    if args.solo:
        pedidos = {int(n) for n in args.solo.split(",") if n.strip()}
        elegidas = [c for c in todas if c.numero in pedidos and c.cmd]
        faltan = sorted(pedidos - {c.numero for c in todas})
        if faltan:
            print(f"no existe la comparación {faltan}", file=sys.stderr)
            return 2
        momento = f"solo={args.solo}"
    elif args.momento == "todas":
        elegidas = [c for c in todas if c.cmd]
        momento = "todas"
    else:
        elegidas = [c for c in todas if c.cmd and args.momento in c.momentos]
        momento = args.momento

    stamp = utc_stamp()
    commit = commit_de_head()
    destino = INDICE / f"REPORTE_mecanismo_{stamp}.md"

    # Regla (a) de run_dir.py, sobre un archivo: si existe, no arranca.
    if not args.sin_reporte and destino.exists():
        print(f"el reporte ya existe y no se pisa: "
              f"{corta(destino)}. Esperá un segundo y volvé a correr.",
              file=sys.stderr)
        return 2

    print(f"mecanismo: momento `{momento}`, {len(elegidas)} comparación(es) que "
          f"existen, en `{commit}`")
    for c in elegidas:
        print(f"  [{c.numero}] {' '.join(c.cmd or [])} ... ", end="", flush=True)
        correr_una(c)
        print(f"código {c.codigo}, {c.segundos:.2f} s")

    texto = escribir_reporte(elegidas, todas, momento, stamp, commit)
    if args.sin_reporte:
        print()
        print(texto)
    else:
        INDICE.mkdir(parents=True, exist_ok=True)
        destino.write_text(texto, encoding="utf-8")
        print(f"\nreporte: {corta(destino)}")

    codigos = [c.codigo for c in elegidas if c.codigo is not None]
    if any(k not in (0, 1) for k in codigos):
        return 2
    return 1 if any(k == 1 for k in codigos) else 0


if __name__ == "__main__":
    sys.exit(main())
