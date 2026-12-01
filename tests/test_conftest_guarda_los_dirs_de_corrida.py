"""
test_conftest_guarda_los_dirs_de_corrida.py — el guardia de `tests/conftest.py`

Punto (2) del texto 30 v3.1: *"la suite: ningún test escribe fuera de un
directorio propio de la corrida"*. El guardia autouse de `conftest.py` compara
una foto de los directorios de corrida antes y después de cada test, y falla
nombrando lo que apareció o creció.

**Lo que se mide acá es la foto**, que es lo que decide si el guardia ve algo.
Se mide sobre `tmp_path` y no sobre el repo, por la razón obvia: un test que
escribiera en el repo para probar el guardia lo activaría.

Es la contracara del control positivo de `tests/test_run_dir_oneshot.py`: allá
una corrida sobre un directorio que existe se niega a arrancar; acá un archivo
que aparece se ve.
"""

from __future__ import annotations

from pathlib import Path

from conftest import _DIRS_DE_CORRIDA, foto_de_los_dirs


def test_un_archivo_nuevo_se_ve(tmp_path):
    d = tmp_path / "corrida"
    d.mkdir()
    antes = foto_de_los_dirs([d])
    assert antes == {}

    (d / "corpus_state.json").write_text("{}", encoding="utf-8")

    despues = foto_de_los_dirs([d])
    nuevos = [n for n in despues if n not in antes]
    assert nuevos == [str(d / "corpus_state.json")]


def test_un_append_sobre_un_archivo_que_ya_estaba_se_ve(tmp_path):
    """
    Lo que la primera versión del guardia dejaba pasar: el archivo ya existía,
    así que el nombre ya estaba en la foto y el crecimiento no se veía.
    """
    d = tmp_path / "corrida"
    d.mkdir()
    jsonl = d / "monitor_trajectory.jsonl"
    jsonl.write_text('{"tick": 1}\n', encoding="utf-8")
    antes = foto_de_los_dirs([d])

    with jsonl.open("a", encoding="utf-8") as f:
        f.write('{"tick": 2}\n')

    despues = foto_de_los_dirs([d])
    assert [n for n in despues if n not in antes] == []
    crecieron = [n for n, t in despues.items() if n in antes and t != antes[n]]
    assert crecieron == [str(jsonl)]


def test_un_subdirectorio_nuevo_se_ve(tmp_path):
    d = tmp_path / "corrida"
    d.mkdir()
    antes = foto_de_los_dirs([d])

    (d / "_state_nueva").mkdir()

    despues = foto_de_los_dirs([d])
    assert [n for n in despues if n not in antes] == [str(d / "_state_nueva")]
    # Un directorio entra con -1: no se le mira el tamaño.
    assert despues[str(d / "_state_nueva")] == -1


def test_no_baja_recursivamente(tmp_path):
    """
    **La limitación, declarada.** Un archivo dos niveles adentro no se ve: es
    el precio de no recorrer `process/` en cada uno de los 1008 tests.
    """
    d = tmp_path / "corrida"
    (d / "sub").mkdir(parents=True)
    antes = foto_de_los_dirs([d])

    (d / "sub" / "adentro.json").write_text("{}", encoding="utf-8")

    assert foto_de_los_dirs([d]) == antes


def test_un_directorio_que_no_existe_no_rompe(tmp_path):
    assert foto_de_los_dirs([tmp_path / "no_existe"]) == {}


def test_los_dirs_de_corrida_existen_y_estan_en_este_repo():
    """
    Los cuatro lugares donde una corrida escribe. **Atado a la corrida y no a
    la constante:** se verifica que existan de verdad, que uno de ellos sea la
    raíz de *este* repo —la que tiene el `.git`— y que los otros tres estén
    adentro. No se repite la tupla, que es lo que haría pasar el test aunque la
    tupla estuviera mal.
    """
    dirs = [Path(d) for d in _DIRS_DE_CORRIDA]
    assert len(dirs) == 4
    for d in dirs:
        assert d.is_dir(), d

    raices = [d for d in dirs if (d / ".git").exists()]
    assert len(raices) == 1, f"una sola raíz de repo, y hay {raices}"
    raiz = raices[0]
    for d in dirs:
        assert d == raiz or raiz in d.parents, f"{d} no está en {raiz}"

    # Y los tres de adentro son distintos entre sí: una tupla con el mismo
    # directorio repetido mediría una sola vez.
    assert len(set(dirs)) == 4
