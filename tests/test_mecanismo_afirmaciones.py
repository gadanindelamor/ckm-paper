"""
test_mecanismo_afirmaciones.py — el paso 7 de `TASK_mecanismo_v1`

La **comparación 7** de `docs/tasks/MECANISMO_texto34.md` §5:
`tools/verify/verificar_afirmaciones.py`, lo que el paper declara verificable
contra la salida de su comando, hoy.

| qué | por qué está acá |
|---|---|
| sin `fuente/afirmaciones.toml` **no se inventa ninguna fila** | la fuente la escribe Opus (§4): Code la lee y la corre |
| una afirmación cuyo comando confirma lo esperado → VERIFICADA | el control |
| una cuyo comando **no** lo confirma → DIVERGENTE, y sale con 1 | el hallazgo |
| una sin comando → SIN_COMANDO, y **no** es un hallazgo | su conteo es el mapa de la Fase D (§8.1) |
| una que no se puede correr → NO_PUDE, y sale con 2 | "no pude revisar" no es "no encontré" |
| una marcada `pesado` no corre salvo `--pesados` | un driver de enumeración puede tardar horas |
| el comando corre **sin shell** | un pipe dentro de un `.toml` no es trazable |

**Lo que NO se mide acá (M.M.):** si una afirmación es verdadera o pertinente;
si su comando mide lo que ella dice; y **lo que nadie declaró**, que es la
grieta mayor — una afirmación del paper que no está en la fuente no se verifica
y el reporte no puede saber que falta.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="module")
def va():
    ruta = RAIZ / "tools" / "verify" / "verificar_afirmaciones.py"
    spec = importlib.util.spec_from_file_location("verificar_afirmaciones_t", ruta)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["verificar_afirmaciones_t"] = mod
    spec.loader.exec_module(mod)
    return mod


def _fuente(tmp_path: Path, cuerpo: str) -> Path:
    d = tmp_path / "fuente"
    d.mkdir(exist_ok=True)
    (d / "afirmaciones.toml").write_text(cuerpo, encoding="utf-8")
    return d


# ───────────────────────────────────────────────────────────────────────────
# La fuente es de Opus
# ───────────────────────────────────────────────────────────────────────────

def test_sin_la_fuente_no_se_inventa_nada(va, tmp_path, monkeypatch, capsys):
    vacio = tmp_path / "sin_fuente"
    vacio.mkdir()
    monkeypatch.setattr(sys, "argv", ["x", "--fuente", str(vacio)])
    assert va.main() == 2
    salida = capsys.readouterr().out
    assert "no se inventa" in salida
    assert "Opus" in salida, "tiene que decir de quién es la fuente"


def test_leer_devuelve_none_si_no_existe(va, tmp_path):
    assert va.leer(tmp_path) is None


def test_una_fuente_vacia_lo_dice_y_no_es_un_hallazgo(va, tmp_path, monkeypatch,
                                                      capsys):
    d = _fuente(tmp_path, "# ninguna fila\n")
    monkeypatch.setattr(sys, "argv", ["x", "--fuente", str(d)])
    assert va.main() == 0
    assert "también es el dato" in capsys.readouterr().out


# ───────────────────────────────────────────────────────────────────────────
# Las cuatro clases
# ───────────────────────────────────────────────────────────────────────────

def test_una_afirmacion_que_su_comando_confirma(va, capsys):
    filas = [{"id": "ok", "afirmacion": "el repo tiene CONVENTIONS",
              "donde": "readme/", "comando": "git ls-files readme/CONVENTIONS.md",
              "esperado": "readme/CONVENTIONS.md"}]
    assert va.verificar(filas) == 0
    assert "1 VERIFICADAS" in capsys.readouterr().out


def test_una_afirmacion_que_su_comando_desmiente(va, capsys):
    filas = [{"id": "mal", "afirmacion": "algo que no es",
              "donde": "ninguna parte", "comando": "git ls-files readme/CONVENTIONS.md",
              "esperado": "un_texto_que_no_va_a_salir"}]
    assert va.verificar(filas) == 1
    salida = capsys.readouterr().out
    assert "DIVERGENTE" in salida
    assert "esperaba" in salida and "salió" in salida, \
        "tiene que mostrar las dos puntas"


@pytest.mark.parametrize("comando", ["sin_comando", "", None])
def test_sin_comando_no_es_un_hallazgo_y_se_cuenta(va, capsys, comando):
    filas = [{"id": "abierta", "afirmacion": "la interacción es coordinación",
              "donde": "paper §1", "comando": comando, "esperado": ""}]
    assert va.verificar(filas) == 0
    salida = capsys.readouterr().out
    assert "1 SIN_COMANDO" in salida
    assert "no es un hallazgo" in salida.lower() or "es el dato" in salida


def test_lo_que_no_se_puede_correr_sale_con_2(va, capsys):
    filas = [{"id": "roto", "afirmacion": "x", "donde": "y",
              "comando": "un_comando_que_no_existe_nunca", "esperado": "z"}]
    assert va.verificar(filas) == 2
    assert "NO_PUDE" in capsys.readouterr().out


def test_una_pesada_no_corre_salvo_que_se_pida(va, capsys):
    filas = [{"id": "lenta", "afirmacion": "x", "donde": "y",
              "comando": "sleep 99999", "esperado": "z", "pesado": True}]
    assert va.verificar(filas) == 0
    assert "1 pesadas no corridas" in capsys.readouterr().out


def test_solo_filtra_por_id(va, capsys):
    filas = [
        {"id": "una", "afirmacion": "a", "donde": "d", "comando": "sin_comando"},
        {"id": "otra", "afirmacion": "b", "donde": "d", "comando": "sin_comando"},
    ]
    va.verificar(filas, solo="una")
    assert "1 afirmaciones" in capsys.readouterr().out


# ───────────────────────────────────────────────────────────────────────────
# Sin shell
# ───────────────────────────────────────────────────────────────────────────

def test_el_comando_corre_sin_shell(va):
    """Un pipe dentro de un `.toml` no es trazable: no se interpreta."""
    codigo, salida = va.correr("echo hola | grep chau", timeout=30)
    assert codigo == 0
    assert "hola | grep chau" in salida, \
        "el pipe se pasa como argumento, no se interpreta"


def test_un_comando_vacio_no_se_corre(va):
    codigo, salida = va.correr("   ", timeout=30)
    assert codigo == 125 and "vacío" in salida


def test_el_timeout_es_no_pude_y_no_un_hallazgo(va):
    codigo, salida = va.correr("sleep 5", timeout=1)
    assert codigo == 124 and "TIMEOUT" in salida


# ───────────────────────────────────────────────────────────────────────────
# El borrador que Code propuso
# ───────────────────────────────────────────────────────────────────────────

def test_el_borrador_propuesto_compila_y_corre(va, tmp_path, monkeypatch):
    """La capa 1 propuesta el 14 nov 2026: las fuentes del paper están en el repo.

    Vive como borrador fuera de `fuente/`, porque la fuente es de Opus. Si este
    test falla, el paper cita como fuente algo que ya no está en el repo — que es
    justo lo que la comparación 7 existe para encontrar.
    """
    borrador = RAIZ / "docs" / "tasks" / "PROPUESTA_afirmaciones_capa1_14nov2026.toml"
    d = tmp_path / "fuente"
    d.mkdir()
    (d / "afirmaciones.toml").write_text(
        borrador.read_text(encoding="utf-8"), encoding="utf-8")
    filas = va.leer(d)
    assert filas and len(filas) >= 20
    monkeypatch.setattr(sys, "argv", ["x", "--fuente", str(d)])
    assert va.main() == 0
