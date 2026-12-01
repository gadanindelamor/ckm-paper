"""
test_gate_vivos.py — el paso 9 de `TASK_mecanismo_v1`: el gate de los vivos

**El criterio de cierre:** *"un vivo con un driver de ruta fija **no arranca**"*.
Y lo que decidió delamor (13 nov 2026): el gate **frena y dice qué driver y qué
ruta**, y él **puede correrlo igual** con una línea explícita que **queda en el
log del vivo**.

| qué | por qué está acá |
|---|---|
| un driver con ruta fija **frena el vivo** | el criterio de cierre |
| el mensaje dice **qué archivo y qué ruta** | frenar sin decir qué no sirve |
| con `--correr-igual "<razón>"` **arranca**, y la razón queda en el log | la decisión es de delamor, no del gate |
| una bandera **sin razón** no atraviesa | una bandera pelada no dice nada en el log |
| lo que escribe por `run_path`/`state_dir` **no frena** | es lo que el oneshot pide |
| los módulos que el server importa, hoy, **no frenan** | si frenaran, el gate rompería el vivo en vez de cuidarlo |
| sin la medición, el gate **frena** | un gate que no mide y deja pasar declara una verificación que no ocurrió |
| `server.py` llama al gate **antes** de conectar el canal | un gate que corre después no frena nada |

**Lo que NO se mide acá (M.M.):** el server **no se arranca** —un vivo no se
corre sin orden explícita de delamor (`CLAUDE.md`)—, así que la llamada en
`server.py` se verifica leyendo su AST, no ejecutándola. Tampoco se mide la
escritura indirecta: si un driver llama a otro módulo que escribe con ruta fija,
el gate no lo ve.
"""

from __future__ import annotations

import ast
import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "iap_chatroom"))

import gate_vivos                                              # noqa: E402

# El driver que P23 pisó: escribe `_REPO_ROOT / "process/experiments/…json"`.
DRIVER_DE_RUTA_FIJA = "iap_chatroom/tests/test_armstrong_via_corpus_v3.py"


@pytest.fixture()
def log():
    lineas: list[str] = []
    return lineas, lineas.append


# ───────────────────────────────────────────────────────────────────────────
# El criterio de cierre
# ───────────────────────────────────────────────────────────────────────────

def test_un_driver_con_ruta_fija_no_deja_arrancar(log):
    lineas, escribir = log
    with pytest.raises(gate_vivos.VivoFrenado) as e:
        gate_vivos.gate([DRIVER_DE_RUTA_FIJA], log=escribir)
    assert "ruta fija" in str(e.value)
    texto = "\n".join(lineas)
    assert "EL VIVO NO ARRANCA" in texto
    assert "test_armstrong_via_corpus_v3.py" in texto, "tiene que decir qué driver"
    assert "process/experiments/armstrong_via_corpus_v3_summary.json" in texto, \
        "y qué ruta"
    assert "P23" in texto, "y por qué importa"


def test_con_orden_explicita_arranca_y_la_razon_queda_en_el_log(log):
    lineas, escribir = log
    razon = "delamor, 14 nov: reproducir P23 a propósito"
    estado = gate_vivos.gate([DRIVER_DE_RUTA_FIJA], orden_explicita=razon,
                             log=escribir)
    texto = "\n".join(lineas)
    assert estado["hallazgos"], "el hallazgo sigue estando: no se tapa"
    assert "ATRAVESADO por orden explícita" in texto
    assert razon in texto, "la razón queda en el log del vivo"
    assert "NO ARRANCA" not in texto, \
        "con orden explícita arranca: decir que no arranca sería falso"


@pytest.mark.parametrize("argv, esperado", [
    (["server.py"], None),
    (["server.py", "--correr-igual", "porque lo digo yo"], "porque lo digo yo"),
    (["server.py", "--correr-igual=una razón"], "una razón"),
    (["server.py", "--correr-igual"], None),
    (["server.py", "--correr-igual", "   "], None),
    (["server.py", "--state-dir", "x", "--correr-igual", "r"], "r"),
])
def test_la_bandera_necesita_una_razon(argv, esperado):
    """Una bandera pelada no atraviesa: no diría nada en el log."""
    assert gate_vivos.orden_de_argv(argv) == esperado


# ───────────────────────────────────────────────────────────────────────────
# Lo que no frena
# ───────────────────────────────────────────────────────────────────────────

def test_lo_que_escribe_por_la_corrida_no_frena(tmp_path, log):
    lineas, escribir = log
    p = tmp_path / "driver_ok.py"
    p.write_text('from pathlib import Path\n\n\n'
                 'def correr(run_dir):\n'
                 '    from run_dir import run_path\n'
                 '    run_path(run_dir, "salida.json").write_text("{}")\n',
                 encoding="utf-8")
    estado = gate_vivos.gate([str(p)], log=escribir)
    assert estado["hallazgos"] == []
    assert "El vivo arranca" in "\n".join(lineas)


def test_los_modulos_que_el_server_importa_hoy_no_frenan(log):
    """Si esto falla, el gate rompería el vivo en lugar de cuidarlo.

    Medido el 14 nov 2026 al cerrar el paso 9: 37 `.py` mirados, 0 escrituras
    con ruta fija. `*/tests/` queda afuera a propósito: son drivers, y el server
    no los importa.
    """
    lineas, escribir = log
    estado = gate_vivos.gate(log=escribir)
    assert estado["pudo_medir"] is True
    assert estado["hallazgos"] == [], "\n".join(lineas)
    assert estado["archivos"] > 20, "el fixture necesita mirar el instrumento"


# ───────────────────────────────────────────────────────────────────────────
# Sin la medición
# ───────────────────────────────────────────────────────────────────────────

def test_sin_la_comparacion_10_el_gate_frena(monkeypatch, log):
    """Un gate que no mide y deja arrancar declara lo que no verificó."""
    lineas, escribir = log
    monkeypatch.setattr(gate_vivos, "_medidor", lambda: None)
    with pytest.raises(gate_vivos.VivoFrenado):
        gate_vivos.gate(log=escribir)
    assert "NO PUDE MEDIR" in "\n".join(lineas)


def test_sin_la_medicion_la_orden_explicita_tambien_atraviesa(monkeypatch, log):
    lineas, escribir = log
    monkeypatch.setattr(gate_vivos, "_medidor", lambda: None)
    gate_vivos.gate(orden_explicita="delamor: corré igual", log=escribir)
    assert "ATRAVESADO" in "\n".join(lineas)


def test_revisar_no_frena_nada(monkeypatch):
    """`revisar()` existe para mirar sin que nada se detenga."""
    estado = gate_vivos.revisar([DRIVER_DE_RUTA_FIJA])
    assert estado["hallazgos"], "mide igual"
    # y no levantó nada


# ───────────────────────────────────────────────────────────────────────────
# El lugar de la llamada en server.py
# ───────────────────────────────────────────────────────────────────────────

def test_server_llama_al_gate_antes_de_conectar_el_canal():
    """Leído del AST: el server **no se arranca** en la suite (es un vivo).

    Un gate que corriera después de `channel.add_callback(...)` ya no frena
    nada: el canal estaría vivo.
    """
    fuente = (RAIZ / "iap_chatroom" / "server.py").read_text(encoding="utf-8")
    arbol = ast.parse(fuente)
    linea_gate = linea_callback = None
    for n in ast.walk(arbol):
        if isinstance(n, ast.Call):
            f = n.func
            if isinstance(f, ast.Attribute) and f.attr == "gate" and linea_gate is None:
                linea_gate = n.lineno
            if isinstance(f, ast.Attribute) and f.attr == "add_callback":
                linea_callback = n.lineno
    assert linea_gate is not None, "server.py tiene que llamar al gate"
    assert linea_callback is not None, "el fixture necesita el add_callback"
    assert linea_gate < linea_callback


def test_server_le_pasa_la_orden_de_argv():
    fuente = (RAIZ / "iap_chatroom" / "server.py").read_text(encoding="utf-8")
    assert "orden_de_argv(sys.argv)" in fuente
    assert "--correr-igual" in fuente, "el uso tiene que estar documentado"
