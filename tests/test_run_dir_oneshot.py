"""
test_run_dir_oneshot.py — el mecanismo oneshot de `iap_chatroom/run_dir.py`

Punto (2) del texto 30 v3.1. Las cuatro reglas que se miden acá:

- **(a)** una corrida cuya carpeta de destino **ya existe** se niega a arrancar
  — el control positivo, `test_una_carpeta_que_existe_niega_la_corrida`;
- **(b)** una salida que se iría del directorio no se resuelve;
- **(c)** una corrida que termina deja su copia en `process/` con el contenido
  **idéntico**, verificado por `sha256` archivo por archivo;
- **(d)** un log generado *fuera* del directorio se copia también.

Y la **mutación**, que es lo que le da valor al control positivo: se carga una
copia del módulo **sin la guarda de (a)** y se mide que entonces el control
pasa de largo. Sin eso, el control positivo podría estar pasando por cualquier
otra razón.

Ningún test de acá escribe en el repo: todo va a `tmp_path`, incluido el
`process/` de destino, que `copy_run_to_process()` acepta por parámetro
justamente para esto.
"""

from __future__ import annotations

import hashlib
from datetime import datetime, timezone
from pathlib import Path

import pytest

from iap_chatroom import run_dir


def _sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def _arbol(base: Path) -> dict[str, str]:
    """Cada archivo del árbol, por su ruta relativa, con su sha256."""
    return {
        str(p.relative_to(base)): _sha256(p)
        for p in sorted(base.rglob("*"))
        if p.is_file()
    }


def _una_corrida(run: Path) -> None:
    """Lo que escribe una corrida: un snapshot, un JSONL y un subdirectorio."""
    (run / "corpus_state.json").write_text('{"texts": 3}\n', encoding="utf-8")
    (run / "monitor_trajectory.jsonl").write_text(
        '{"tick": 1}\n{"tick": 2}\n', encoding="utf-8"
    )
    (run / "sub").mkdir()
    (run / "sub" / "device_log.jsonl").write_text('{"d": "A"}\n',
                                                  encoding="utf-8")


# ── (a) la guarda, y el control positivo ─────────────────────────────────────


def test_crea_el_directorio_y_lo_devuelve(tmp_path):
    destino = tmp_path / "corridas" / "_state_nueva"
    assert not destino.exists()

    creado = run_dir.create_run_dir(destino)

    assert creado == destino
    assert creado.is_dir()
    # Los padres que faltaban se crearon: `corridas/` no existía.
    assert (tmp_path / "corridas").is_dir()
    assert list(creado.iterdir()) == []


def test_una_carpeta_que_existe_niega_la_corrida(tmp_path):
    """
    **El control positivo de (a).** La carpeta existe —y está vacía, que es el
    caso en el que más fácil sería seguir de largo—: la corrida no arranca.
    """
    destino = tmp_path / "_state_ya_estaba"
    destino.mkdir()

    with pytest.raises(run_dir.RunDirExists) as e:
        run_dir.create_run_dir(destino)

    # El mensaje nombra el directorio: es lo que la regla pide decir.
    assert str(destino) in str(e.value)
    # Y no lo tocó: sigue existiendo y sigue vacío.
    assert destino.is_dir()
    assert list(destino.iterdir()) == []


def test_una_carpeta_con_contenido_no_se_pisa_ni_se_limpia(tmp_path):
    destino = tmp_path / "_state_con_algo"
    destino.mkdir()
    _una_corrida(destino)
    antes = _arbol(destino)

    with pytest.raises(run_dir.RunDirExists):
        run_dir.create_run_dir(destino)

    assert _arbol(destino) == antes


def test_sin_la_guarda_de_a_el_control_positivo_pasaria_de_largo(tmp_path):
    """
    **La mutación.** Se carga el módulo sin la guarda de (a) y se mide que
    entonces `create_run_dir()` sobre un directorio que existe **no levanta**.

    Es lo que le da valor al control positivo: ata el `RunDirExists` de
    `test_una_carpeta_que_existe_niega_la_corrida` a **estas tres líneas** del
    código y no a cualquier otra cosa. Si alguien saca la guarda, aquel test
    se pone rojo, y éste dice por qué.
    """
    fuente = Path(run_dir.__file__).read_text(encoding="utf-8")
    guarda = "    if destino.exists():"
    assert guarda in fuente, (
        "la guarda de (a) cambió de forma: este test busca "
        f"{guarda!r} en {run_dir.__file__}"
    )

    # Se saca el `if` y su `raise` (el bloque entero, hasta el `mkdir`).
    antes, despues = fuente.split(guarda, 1)
    resto = despues.split("    destino.mkdir(parents=True)", 1)[1]
    mutado = antes + "    destino.mkdir(parents=True)" + resto

    ns: dict = {"__file__": run_dir.__file__, "__name__": "run_dir_mutado"}
    exec(compile(mutado, "<run_dir sin la guarda de (a)>", "exec"), ns)

    destino = tmp_path / "_state_ya_estaba"
    destino.mkdir()

    # Sin la guarda, pasa de largo: el `mkdir(parents=True)` sobre un
    # directorio que ya existe levanta `FileExistsError` del sistema, **no**
    # `RunDirExists`, y sin mensaje que diga qué pasó ni qué hacer.
    with pytest.raises(FileExistsError) as e:
        ns["create_run_dir"](destino)
    assert not isinstance(e.value, run_dir.RunDirExists)
    assert "no se pisa" not in str(e.value)


# ── (b) se escribe sólo adentro ──────────────────────────────────────────────


def test_run_path_resuelve_adentro(tmp_path):
    run = run_dir.create_run_dir(tmp_path / "_state")
    assert run_dir.run_path(run, "server.log") == (run / "server.log").resolve()
    assert run_dir.run_path(run, "sub/out.json") == (
        run / "sub" / "out.json").resolve()


@pytest.mark.parametrize("afuera", ["../fuga.json", "/etc/passwd", "."])
def test_run_path_no_deja_salir_del_directorio(tmp_path, afuera):
    run = run_dir.create_run_dir(tmp_path / "_state")
    with pytest.raises(ValueError):
        run_dir.run_path(run, afuera)


# ── (c) la copia a process/, idéntica ────────────────────────────────────────


def test_la_copia_queda_en_process_con_el_contenido_identico(tmp_path):
    run = run_dir.create_run_dir(tmp_path / "_state_S2-C0")
    _una_corrida(run)
    origen = _arbol(run)
    process = tmp_path / "process"
    process.mkdir()

    destino = run_dir.copy_run_to_process(
        run, "state_S2-C0_intentoX", process_dir=process,
        when=datetime(2026, 11, 11, 4, 5, 6, tzinfo=timezone.utc),
    )

    # El nombre: la convención de `process/state_S2-C0_intento6_20261106T043301Z/`.
    assert destino.name == "state_S2-C0_intentoX_20261111T040506Z"
    assert destino.parent == process
    # Idéntico, archivo por archivo, por sha256 — y los tres archivos, con el
    # subdirectorio adentro.
    assert _arbol(destino) == origen
    assert len(origen) == 3
    # Copia, no mueve: el directorio de la corrida quedó como estaba.
    assert _arbol(run) == origen


def test_dos_copias_de_la_misma_corrida_no_se_pisan(tmp_path):
    run = run_dir.create_run_dir(tmp_path / "_state")
    _una_corrida(run)
    process = tmp_path / "process"
    process.mkdir()
    sello = datetime(2026, 11, 11, 4, 5, 6, tzinfo=timezone.utc)

    primera = run_dir.copy_run_to_process(run, "corrida",
                                          process_dir=process, when=sello)
    antes = _arbol(primera)

    with pytest.raises(run_dir.RunDirExists):
        run_dir.copy_run_to_process(run, "corrida",
                                    process_dir=process, when=sello)

    assert _arbol(primera) == antes


def test_un_run_name_no_elige_donde_escribir(tmp_path):
    run = run_dir.create_run_dir(tmp_path / "_state")
    process = tmp_path / "process"
    process.mkdir()
    for malo in ["../afuera", "con/barra", "", "-empieza-con-guion"]:
        with pytest.raises(ValueError):
            run_dir.copy_run_to_process(run, malo, process_dir=process)
    assert list(process.iterdir()) == []


def test_sin_directorio_de_corrida_no_hay_copia(tmp_path):
    process = tmp_path / "process"
    process.mkdir()
    with pytest.raises(FileNotFoundError):
        run_dir.copy_run_to_process(tmp_path / "no_existe", "corrida",
                                    process_dir=process)
    assert list(process.iterdir()) == []


# ── (d) lo que se generó afuera ──────────────────────────────────────────────


def test_un_log_de_afuera_se_copia_a_outside(tmp_path):
    run = run_dir.create_run_dir(tmp_path / "_state")
    _una_corrida(run)
    log = tmp_path / "_server_caso0.log"
    log.write_text("arranco\nrespondio\n", encoding="utf-8")
    process = tmp_path / "process"
    process.mkdir()

    destino = run_dir.copy_run_to_process(
        run, "corrida", extra_files=[log], process_dir=process)

    copiado = destino / "outside" / "_server_caso0.log"
    assert _sha256(copiado) == _sha256(log)
    # Y sigue afuera, donde la corrida lo dejó.
    assert log.is_file()


def test_un_extra_file_que_no_esta_no_se_traga(tmp_path):
    run = run_dir.create_run_dir(tmp_path / "_state")
    _una_corrida(run)
    process = tmp_path / "process"
    process.mkdir()

    with pytest.raises(FileNotFoundError):
        run_dir.copy_run_to_process(
            run, "corrida", extra_files=[tmp_path / "no_esta.log"],
            process_dir=process)
