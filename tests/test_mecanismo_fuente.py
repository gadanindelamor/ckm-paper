"""
test_mecanismo_fuente.py — la unidad 2 de `TASK_mecanismo_v1` (pasos 4, 5 y 6)

Lo que se mide de `tools/mecanismo/generar_listados.py`:

| qué | de qué paso |
|---|---|
| **un frente sin dueño no compila**, y no se escribe nada | paso 6, su criterio de cierre |
| una fila con más o menos celdas que columnas no compila | paso 6 (un desalineado corre las columnas y miente) |
| `frentes` sin ninguna columna de dueño no compila | paso 6: sacar la columna tiene que romper, no hacer pasar |
| **la fuente de hoy compila** | el criterio, vuelto a medir por la suite |
| la columna "en el código" **sale de `grep`**, no de la celda | paso 5, su criterio de cierre |
| un `.py` nombrado **sin carpeta** se busca por nombre | paso 5: el falso positivo de la primera corrida |
| la prosa que la medición no lleva **se cuenta** | paso 5: lo que se pierde al medir, dicho y no tapado |
| el `.md` generado lleva **todas** las filas de la fuente | pasos 4 y 6 |

**Lo que NO se mide acá (M.M.):** si una fila dice la verdad; si el listado
generado se lee bien; y si la fuente **debería** tener una fila que no tiene —
una fila que nadie escribió no se extraña, y ésa es la grieta del diseño (§7).
"""

from __future__ import annotations

import importlib.util
import sys
import tomllib
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="module")
def gen():
    ruta = RAIZ / "tools" / "mecanismo" / "generar_listados.py"
    spec = importlib.util.spec_from_file_location("generar_listados_t", ruta)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["generar_listados_t"] = mod
    spec.loader.exec_module(mod)
    return mod


def _fuente(**columnas_y_filas) -> dict:
    """Un TOML de fuente mínimo, en la forma que escribe el bootstrap."""
    return {"tabla": [columnas_y_filas]}


# ───────────────────────────────────────────────────────────────────────────
# Paso 6 — la validación
# ───────────────────────────────────────────────────────────────────────────

def test_un_frente_sin_duenio_no_compila(gen):
    datos = _fuente(seccion="1. Las fases",
                    columnas=["fase", "qué es", "de quién"],
                    fila=[{"celdas": ["**A**", "el paper", "Opus"]},
                          {"celdas": ["**B**", "el código", "   "]}])
    errores = gen.validar("frentes", datos)
    assert len(errores) == 1
    assert "de quién" in errores[0] and "vacía" in errores[0]
    assert "**B**" in errores[0], "tiene que decir cuál fila"
    assert "1. Las fases" in errores[0], "y en qué sección"


def test_una_fila_desalineada_no_compila(gen):
    datos = _fuente(seccion="s", columnas=["a", "b", "de quién"],
                    fila=[{"celdas": ["x", "y"]}])
    errores = gen.validar("frentes", datos)
    assert any("2 celdas" in e and "3 columnas" in e for e in errores)
    assert any("miente" in e for e in errores)


def test_frentes_sin_ninguna_columna_de_duenio_no_compila(gen):
    """Sacar la columna tiene que romper la validación, no hacerla pasar."""
    datos = _fuente(seccion="s", columnas=["fase", "qué es"],
                    fila=[{"celdas": ["**A**", "el paper"]}])
    errores = gen.validar("frentes", datos)
    assert any("ninguna tabla tiene columna de dueño" in e for e in errores)


def test_una_tabla_sin_columna_de_duenio_no_exige_duenio(gen):
    """Lo cerrado y los candidatos a abandono no llevan dueño, y es correcto."""
    datos = {"tabla": [
        {"seccion": "1", "columnas": ["fase", "de quién"],
         "fila": [{"celdas": ["**A**", "Opus"]}]},
        {"seccion": "3. Lo que está cerrado", "columnas": ["cerrado", "con qué"],
         "fila": [{"celdas": ["algo", "un REG"]}]},
    ]}
    assert gen.validar("frentes", datos) == []


def test_objetos_y_codigos_exigen_la_columna_que_nombra_la_cosa(gen):
    objetos = _fuente(seccion="s", columnas=["nombre", "una frase"],
                      fila=[{"celdas": ["", "una frase"]}])
    assert any("nombre" in e for e in gen.validar("objetos", objetos))
    codigos = _fuente(seccion="s", columnas=["clave", "qué es"],
                      fila=[{"celdas": ["", "qué es"]}])
    assert any("clave" in e for e in gen.validar("codigos", codigos))


@pytest.mark.parametrize("familia", ["codigos", "objetos", "frentes"])
def test_la_fuente_de_hoy_compila(gen, familia):
    """El criterio de cierre de los pasos 4, 5 y 6, medido por la suite.

    Si esto falla, alguien dejó una fila sin su columna obligatoria o
    desalineada en `fuente/`, y los listados no se pueden generar.
    """
    toml = RAIZ / "fuente" / f"{familia}.toml"
    datos = tomllib.loads(toml.read_text(encoding="utf-8"))
    assert gen.validar(familia, datos) == []


def test_una_fuente_que_no_compila_no_escribe_nada(gen, tmp_path, monkeypatch,
                                                   capsys):
    """El control plantado del paso 6, por el camino de `main()`."""
    fuente = tmp_path / "fuente"
    fuente.mkdir()
    (fuente / "frentes.toml").write_text(
        '[[tabla]]\n'
        'seccion = "1"\n'
        'columnas = ["fase", "de quién"]\n'
        '  [[tabla.fila]]\n'
        '  celdas = ["**A**", ""]\n', encoding="utf-8")
    destino = tmp_path / "salida"
    monkeypatch.setattr(sys, "argv",
                        ["generar_listados.py", "--salida", str(destino),
                         "--familia", "frentes", "--fuente", str(fuente)])
    assert gen.main() == 2
    assert not destino.exists(), "ni la carpeta se crea"
    assert "NO COMPILA" in capsys.readouterr().out


# ───────────────────────────────────────────────────────────────────────────
# Paso 5 — la columna medida
# ───────────────────────────────────────────────────────────────────────────

def test_la_columna_sale_de_grep_y_no_de_la_celda(gen):
    """`celda_medida` no copia nada: arma la celda con lo que mide."""
    medida, faltan, _ = gen.celda_medida("`build_first_W` lo construye")
    assert faltan == []
    assert "services/corpus_service.py" in medida
    assert "lo construye" not in medida, "la prosa de la celda no se copia"


def test_un_simbolo_que_no_esta_sale_como_no_aparece(gen):
    medida, faltan, _ = gen.celda_medida("`un_simbolo_que_nadie_escribio`")
    assert "no aparece" in medida
    assert faltan == ["un_simbolo_que_nadie_escribio"]


def test_un_py_sin_carpeta_se_busca_por_nombre(gen):
    """El falso positivo de la primera corrida del paso 5 (14 nov 2026).

    La celda declaraba `epsilon_del_empate_16W.py` sin carpeta, y medirlo contra
    la raíz del repo decía que no existía. Existe: en `experiments/`.
    """
    medida, faltan, _ = gen.celda_medida("`epsilon_del_empate_16W.py`")
    assert faltan == []
    assert "experiments/epsilon_del_empate_16W.py" in medida


def test_un_py_con_carpeta_se_verifica_en_su_carpeta(gen):
    medida, faltan, _ = gen.celda_medida("`services/corpus_service.py`")
    assert faltan == [] and "existe" in medida
    medida, faltan, _ = gen.celda_medida("`services/no_existe_nunca.py`")
    assert faltan == ["services/no_existe_nunca.py"] and "no existe" in medida


def test_la_prosa_que_la_medicion_no_lleva_se_cuenta(gen):
    """Lo que se pierde al medir se dice; no se tapa."""
    _, _, perdio = gen.celda_medida(
        "**no existe como identificador**: es el camino que arman los drivers "
        "(`margen_exacto_14W.py`)")
    assert perdio is True
    _, _, perdio = gen.celda_medida("`build_first_W`, `w_sha`")
    assert perdio is False, "una celda de puros símbolos no pierde nada"


def test_una_celda_sin_nada_medible_lo_dice(gen):
    medida, _, _ = gen.celda_medida("no existe como identificador")
    assert "nada medible declarado" in medida


# ───────────────────────────────────────────────────────────────────────────
# Pasos 4 y 6 — lo generado lleva todas las filas
# ───────────────────────────────────────────────────────────────────────────

@pytest.mark.parametrize("familia, archivo", [
    ("codigos", "GLOSARIO_codigos_v1.md"),
    ("frentes", "FRENTES_v1.md"),
])
def test_lo_generado_lleva_todas_las_filas_de_la_fuente(gen, tmp_path, familia,
                                                        archivo):
    destino = tmp_path / "salida"
    destino.mkdir()
    gen.generar(familia, destino, medir=False)
    generado = (destino / archivo).read_text(encoding="utf-8")

    datos = tomllib.loads(
        (RAIZ / "fuente" / f"{familia}.toml").read_text(encoding="utf-8"))
    filas = [f["celdas"] for t in datos["tabla"] for f in t.get("fila", [])]
    assert filas, "el fixture necesita filas"
    for celdas in filas:
        assert "| " + " | ".join(celdas) + " |" in generado
    for tabla in datos["tabla"]:
        assert f"## {tabla['seccion']}" in generado


def test_lo_generado_declara_que_es_generado_y_que_queda_a_mano(gen, tmp_path):
    destino = tmp_path / "salida"
    destino.mkdir()
    gen.generar("codigos", destino, medir=False)
    texto = (destino / "GLOSARIO_codigos_v1.md").read_text(encoding="utf-8")
    assert "GENERADO de fuente/codigos.toml" in texto
    assert "A MANO" in texto, "lo que la fuente no lleva queda marcado"


# ───────────────────────────────────────────────────────────────────────────
# `P35` — la columna se partió en dos (Opus, 14 nov 2026)
# ───────────────────────────────────────────────────────────────────────────

def test_la_nota_se_copia_y_en_el_codigo_se_mide(gen, tmp_path):
    """`en el código` sale de `grep`; `nota` se copia tal cual.

    Es `P35`: la columna mezclaba un hecho medible con la razón por la que algo
    **no** está en el código, y medirla se comía la razón (24 de 25 celdas, 14
    nov 2026). Opus partió la columna en la fuente; acá se mide que el generador
    trate cada una como corresponde.
    """
    destino = tmp_path / "salida"
    destino.mkdir()
    gen.generar("objetos", destino, medir=True)
    texto = (destino / "GLOSARIO_terminos_objetos_v1.md").read_text(encoding="utf-8")

    datos = tomllib.loads(
        (RAIZ / "fuente" / "objetos.toml").read_text(encoding="utf-8"))
    medidas = notas = 0
    for tabla in datos["tabla"]:
        columnas = tabla["columnas"]
        if "nota" not in columnas or "en el código" not in columnas:
            continue
        i_cod, i_nota = columnas.index("en el código"), columnas.index("nota")
        for fila in tabla.get("fila", []):
            celdas = fila["celdas"]
            nota = celdas[i_nota].strip()
            if nota:
                assert nota in texto, "la nota se copia, no se mide"
                notas += 1
            medida, _, _ = gen.celda_medida(celdas[i_cod])
            assert medida in texto, "la columna del código sale de la medición"
            medidas += 1
    assert notas > 0 and medidas > 0, "el fixture necesita filas con las dos columnas"


def test_una_ausencia_declarada_no_es_un_hallazgo(gen):
    """El caso de `frac_neg`: la nota ya dice que eso no está en el código.

    Medición y declaración **dicen lo mismo**. Contarlo como divergencia era
    leer una coincidencia como un choque (Opus, 14 nov 2026). Es la misma clase
    que la ausencia declarada de `verificar_rutas_en_md.py`.
    """
    assert gen.ausencia_declarada(
        "**no existe como identificador**: medido el 13 nov 2026") is True
    assert gen.ausencia_declarada("no aparece en services/") is True
    assert gen.ausencia_declarada("`services/coco.py` lo construye") is False
    assert gen.ausencia_declarada("") is False


def test_la_fuente_de_hoy_no_deja_ningun_aviso_sin_declarar(gen, tmp_path, capsys):
    """Con `nota` escrita, `objetos` se mide sin divergencias.

    Si esto falla, una fila declara un símbolo que no está en el código **y su
    nota no lo dice**: o el símbolo se fue, o la fila quedó vieja. Las dos cosas
    son del lector, y por eso el aviso existe; lo que este test sostiene es que
    hoy no hay ninguno.
    """
    destino = tmp_path / "salida"
    destino.mkdir()
    avisos = gen.generar("objetos", destino, medir=True)
    capsys.readouterr()
    assert avisos == [], f"avisos sin declarar: {avisos}"
