"""
test_w_author.py — el autor en el corpus (`TASK_w_author_v1`, 14 nov 2026)

**Qué cambia:** el corpus guarda, al lado de cada texto, **su autor tal como lo
da quien lo ingesta**, o `UNKNOWN` si no lo da. Y nada más: W no cambia, y lo
único que se mide con el autor es el presente vertical por autor, reportado y
sin regular.

**Los dos tests que pide la TASK:**

1. **que falle si un texto sin autor sale con un autor que no es `UNKNOWN`.**
   La ausencia de una marca no es la marca de alguien (`WORKFLOW_TRUST_v1.md`
   §5.1, 13 nov 2026). Es la misma regla que `declaracion_sha: null` ya tenía en
   el estado persistido (`I2`);
2. **que falle si W cambia por el autor**: la misma W con y sin autores, **bit a
   bit**.

Y los bordes, que son donde esto se puede romper sin fallar:

- las dos listas tienen que ser **paralelas**, porque el reparto por autor es
  **posicional**: un desalineado no fallaría, mentiría;
- un corpus guardado antes del 14 nov no tiene autores: se lee como `UNKNOWN` y
  **no se le atribuye** nada;
- el canal pasa el `device_id` por el camino real (`on_message`), no por
  `ingest` a mano;
- el panel trae `por_autor` con `usado_para_regular: False`.

**Lo que NO se mide acá (M.M.):** si el autor que declara el canal es el que de
verdad escribió el texto —el corpus guarda **lo declarado**, y la marca puede
faltar o estar equivocada aguas arriba (WORKFLOW §5.1, 14 nov)—; `W_A` propia y
`G[V_A]`, que quedan fuera de esta TASK; y las perspectivas **dentro** de un
device, que son otro orden.
"""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

import numpy as np
import pytest

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))
sys.path.insert(0, str(RAIZ / "services"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from ckm_landscape_config import CKMlandscapeConfig                  # noqa: E402
from corpus_service import AUTHOR_UNKNOWN, CorpusService             # noqa: E402
from landscape_engine import presente_vertical_por_autor             # noqa: E402
from monitor_service import MonitorService                           # noqa: E402

from iap_chatroom.channel import ChatChannel                         # noqa: E402
from iap_chatroom.ckm_monitor import CKMMonitor                      # noqa: E402

from test_serie2_caso0_cp1 import TEXTOS, _Msg                       # noqa: E402

DEVICES = ("device_a", "device_b", "device_c")


def _corpus(tmp_path, nombre="corpus.json", **kw):
    return CorpusService(storage_path=str(tmp_path / nombre),
                         min_texts=5, top_k=10, **kw)


def _sha_de_W(W) -> str:
    """El sha256 de los bytes de W. Bit a bit, no `allclose`."""
    assert W is not None
    return hashlib.sha256(np.ascontiguousarray(W, dtype=np.float64)
                          .tobytes()).hexdigest()


# ───────────────────────────────────────────────────────────────────────────
# (1) un texto sin autor declarado sale UNKNOWN, y nunca otra cosa
# ───────────────────────────────────────────────────────────────────────────

def test_un_texto_sin_autor_declarado_sale_unknown(tmp_path):
    c = _corpus(tmp_path)
    c.ingest(["un texto que nadie firmó"])
    assert c.get_authors() == (AUTHOR_UNKNOWN,)
    assert AUTHOR_UNKNOWN == "UNKNOWN"


def test_el_autor_de_un_lote_no_se_derrama_sobre_el_siguiente(tmp_path):
    """El default no es "el último que ingestó": es "no se sabe"."""
    c = _corpus(tmp_path)
    c.ingest(["de device_a"], authors=["device_a"])
    c.ingest(["sin autor"])
    assert c.get_authors() == ("device_a", AUTHOR_UNKNOWN)


def test_las_dos_listas_son_siempre_paralelas(tmp_path):
    c = _corpus(tmp_path)
    c.ingest(["a", "b"], authors=["d1", "d2"])
    c.ingest(["c"])
    c.ingest(["d", "e"], authors=["d1", "d1"])
    assert len(c.get_authors()) == len(c.get_texts())
    assert c.get_authors() == ("d1", "d2", AUTHOR_UNKNOWN, "d1", "d1")


def test_get_authors_es_de_solo_lectura(tmp_path):
    c = _corpus(tmp_path)
    c.ingest(["x"], authors=["d1"])
    autores = c.get_authors()
    assert isinstance(autores, tuple)
    with pytest.raises(AttributeError):
        autores.append("un autor que nadie declaró")


def test_authors_de_otro_largo_levanta_y_no_ingesta_nada(tmp_path):
    """Un desalineado no se completa ni se recorta: el reparto mentiría."""
    c = _corpus(tmp_path)
    c.ingest(["uno"], authors=["d1"])
    with pytest.raises(ValueError) as e:
        c.ingest(["dos", "tres"], authors=["d2"])
    assert "paralelos" in str(e.value)
    assert c.get_texts() == ("uno",), "no se ingestó nada"
    assert c.get_authors() == ("d1",)


# ───────────────────────────────────────────────────────────────────────────
# (2) W no cambia por el autor — bit a bit
# ───────────────────────────────────────────────────────────────────────────

def test_la_misma_W_con_y_sin_autores_bit_a_bit(tmp_path):
    """Si este test falla, el autor entró al cálculo y W dejó de ser W."""
    sin = _corpus(tmp_path, "sin.json")
    con = _corpus(tmp_path, "con.json")
    sin.ingest(TEXTOS)
    con.ingest(TEXTOS, authors=[DEVICES[i % 3] for i in range(len(TEXTOS))])

    W_sin, W_con = sin.get_W(), con.get_W()
    assert W_sin is not None, "el fixture necesita una W construida"
    assert _sha_de_W(W_sin) == _sha_de_W(W_con)
    assert sin.w_sha() == con.w_sha()
    assert sin.get_nodes() == con.get_nodes()


def test_el_autor_no_entra_a_las_circunstancias_del_calculo(tmp_path):
    """Lo que entra a W lo declara `_clave_de_las_circunstancias()`, y el autor no está.

    Es la otra mitad del test de arriba: uno mide el resultado, éste mira la
    puerta. Si alguien agregara el autor al cálculo, los dos fallarían.
    """
    c = _corpus(tmp_path)
    c.ingest(TEXTOS, authors=[DEVICES[i % 3] for i in range(len(TEXTOS))])
    antes = c._clave_de_las_circunstancias()
    c._authors = ["otro_autor"] * len(c._authors)
    assert c._clave_de_las_circunstancias() == antes


# ───────────────────────────────────────────────────────────────────────────
# El corpus guardado sin autores
# ───────────────────────────────────────────────────────────────────────────

def test_un_corpus_guardado_sin_autores_se_lee_como_unknown(tmp_path):
    """Los estados anteriores al 14 nov 2026 no tienen la clave `authors`."""
    ruta = tmp_path / "viejo.json"
    ruta.write_text(json.dumps({"texts": ["a", "b", "c"], "nodes": [],
                                "W": None}), encoding="utf-8")
    c = CorpusService(storage_path=str(ruta), min_texts=5, top_k=10)
    assert c.get_texts() == ("a", "b", "c")
    assert c.get_authors() == (AUTHOR_UNKNOWN,) * 3


def test_leer_un_corpus_viejo_no_lo_reescribe(tmp_path):
    ruta = tmp_path / "viejo.json"
    original = json.dumps({"texts": ["a"], "nodes": [], "W": None})
    ruta.write_text(original, encoding="utf-8")
    CorpusService(storage_path=str(ruta), min_texts=5, top_k=10)
    assert ruta.read_text(encoding="utf-8") == original, \
        "leer no escribe: el archivo queda como estaba"


def test_el_autor_sobrevive_al_disco(tmp_path):
    ruta = tmp_path / "ida_y_vuelta.json"
    c = CorpusService(storage_path=str(ruta), min_texts=5, top_k=10)
    c.ingest(["uno", "dos"], authors=["d1", "d2"])
    de_nuevo = CorpusService(storage_path=str(ruta), min_texts=5, top_k=10)
    assert de_nuevo.get_authors() == ("d1", "d2")
    assert json.loads(ruta.read_text(encoding="utf-8"))["authors"] == ["d1", "d2"]


# ───────────────────────────────────────────────────────────────────────────
# El camino del canal: el device_id llega al corpus
# ───────────────────────────────────────────────────────────────────────────

def test_el_canal_pasa_el_device_id_al_corpus(tmp_path, monkeypatch):
    """Por `on_message`, que es el camino del vivo, no por `ingest` a mano."""
    monkeypatch.setattr(CKMMonitor, "_instance", None)
    monkeypatch.setattr(ChatChannel, "_instance", None)
    m = CKMMonitor(state_dir=tmp_path / "state", min_texts=3)
    esperados = []
    for i, t in enumerate(TEXTOS[:6]):
        d = DEVICES[i % len(DEVICES)]
        esperados.append(d)
        m.on_message(_Msg(d, t))

    autores = m._corpus.get_authors()
    assert list(autores) == esperados
    assert AUTHOR_UNKNOWN not in autores, \
        "el canal sabe quién escribió: nada tendría que quedar en UNKNOWN"
    assert len(autores) == len(m._corpus.get_texts())


def test_un_mensaje_de_SYSTEM_no_entra_ni_con_autor_ni_sin_el(tmp_path, monkeypatch):
    """Los SYSTEM no entran al corpus desde el CP0b: tampoco traen autor."""
    monkeypatch.setattr(CKMMonitor, "_instance", None)
    monkeypatch.setattr(ChatChannel, "_instance", None)
    m = CKMMonitor(state_dir=tmp_path / "state", min_texts=3)
    m.on_message(_Msg("device_a", TEXTOS[0]))
    m.on_message(_Msg("system", "device_b joined the channel",
                      device_type="SYSTEM"))
    assert m._corpus.get_texts() == (TEXTOS[0],)
    assert m._corpus.get_authors() == ("device_a",)


# ───────────────────────────────────────────────────────────────────────────
# El presente vertical por autor: la función pura
# ───────────────────────────────────────────────────────────────────────────

def test_el_reparto_a_mano():
    """Tres autores, cinco textos, dos órbitas: calculable con lápiz."""
    orbitas = [7, 7, 3, 7, 3]
    autores = ["a", "a", "b", "c", "c"]
    r = presente_vertical_por_autor(orbitas, autores)

    assert r["causa"] is None
    assert r["n"] == 5 and r["n_autores"] == 3
    assert r["autores"]["a"]["n"] == 2
    assert r["autores"]["a"]["orbitas"] == [7]
    assert r["autores"]["a"]["n_orbitas"] == 1
    assert r["autores"]["a"]["n_eff_vertical"] == pytest.approx(1.0)
    assert r["autores"]["b"]["orbitas"] == [3]
    assert r["autores"]["c"]["orbitas"] == [3, 7]
    assert r["autores"]["c"]["n_eff_vertical"] == pytest.approx(2.0)
    # las órbitas compartidas son la arista de G (COMPOSICION §4)
    assert r["orbitas_compartidas"]["a|b"] == []
    assert r["orbitas_compartidas"]["a|c"] == [7]
    assert r["orbitas_compartidas"]["b|c"] == [3]


def test_las_orbitas_son_las_del_todo_no_las_de_cada_autor():
    """La suma de los `n` por autor es el corpus entero, sin perder ninguno."""
    orbitas = [1, 2, 1, 3, 2, 1]
    autores = ["a", "b", "a", "b", "c", "c"]
    r = presente_vertical_por_autor(orbitas, autores)
    assert sum(v["n"] for v in r["autores"].values()) == len(orbitas)
    vistas = set()
    for v in r["autores"].values():
        vistas |= set(v["orbitas"])
    assert vistas == set(orbitas)


def test_un_desalineado_se_dice_y_no_se_mide():
    r = presente_vertical_por_autor([1, 2, 3], ["a", "b"])
    assert r["autores"] == {}
    assert "desalineado" in r["causa"]
    assert "2 autores" in r["causa"] and "3 textos" in r["causa"]


def test_sin_autores_lo_dice_con_su_causa():
    r = presente_vertical_por_autor([1, 2], [])
    assert r["causa"] == "sin_autores"
    assert r["autores"] == {}


def test_todo_unknown_es_un_solo_autor_y_no_es_una_atribucion():
    """Un corpus viejo entero: un solo autor llamado UNKNOWN, y se ve que lo es."""
    r = presente_vertical_por_autor([1, 1, 2], [AUTHOR_UNKNOWN] * 3)
    assert list(r["autores"]) == [AUTHOR_UNKNOWN]
    assert r["autores"][AUTHOR_UNKNOWN]["n"] == 3


def test_es_pura(tmp_path):
    orbitas, autores = [1, 1, 2], ["a", "b", "b"]
    a = presente_vertical_por_autor(orbitas, autores)
    b = presente_vertical_por_autor(orbitas, autores)
    assert a == b


# ───────────────────────────────────────────────────────────────────────────
# El panel
# ───────────────────────────────────────────────────────────────────────────

def test_el_panel_trae_por_autor_y_no_regula_nada(tmp_path):
    c = _corpus(tmp_path)
    autores = [DEVICES[i % len(DEVICES)] for i in range(len(TEXTOS))]
    c.ingest(TEXTOS, authors=autores)
    cfg = CKMlandscapeConfig.create(c.get_W(), sampling_mode="uniform",
                                    n_runs=40, seed=0)
    m = MonitorService(c, storage_path=str(tmp_path / "m.jsonl"),
                       landscape_config=cfg,
                       coco_config={"track_landscape": True})
    panel = m.evaluate("gun control laws reduce violence")
    pa = panel["coco"]["presente_vertical"]["por_autor"]

    assert pa["usado_para_regular"] is False
    assert "mas gruesa" in pa["sesgo_propio"]
    for rep in ("sobre_W", "sobre_W_coco"):
        assert pa[rep]["causa"] is None
        assert pa[rep]["n"] == len(TEXTOS)
        assert set(pa[rep]["autores"]) == set(DEVICES)
        assert sum(v["n"] for v in pa[rep]["autores"].values()) == len(TEXTOS)
        for v in pa[rep]["autores"].values():
            assert v["n_eff_vertical"] <= v["n"], "el techo es su propio n"


def test_el_panel_sin_autores_declarados_los_junta_en_unknown(tmp_path):
    """Un corpus que entró sin autores sigue midiéndose, como un solo UNKNOWN."""
    c = _corpus(tmp_path)
    c.ingest(TEXTOS)
    cfg = CKMlandscapeConfig.create(c.get_W(), sampling_mode="uniform",
                                    n_runs=40, seed=0)
    m = MonitorService(c, storage_path=str(tmp_path / "m.jsonl"),
                       landscape_config=cfg,
                       coco_config={"track_landscape": True})
    pa = m.evaluate(TEXTOS[0])["coco"]["presente_vertical"]["por_autor"]
    assert list(pa["sobre_W"]["autores"]) == [AUTHOR_UNKNOWN]
    assert pa["sobre_W"]["orbitas_compartidas"] == {}
