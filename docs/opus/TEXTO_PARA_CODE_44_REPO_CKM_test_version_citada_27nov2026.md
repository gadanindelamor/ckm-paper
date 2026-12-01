# Texto para Code — 44 — repo ckm — el test de la versión citada, y la suite — 27 nov 2026 (Opus 5.5)

*De dónde viene: tu ARRANQUE del 18 nov (BANDEJA_code) encontró `tests/test_version_citada.py` en rojo desde el paper v41.8; quedó anotado para el próximo bloque (`decisiones_en_el_acto.md`, 18 nov 21:47 UTC). delamor, 27 nov: "texto para Code entonces, así llegamos al punto 4" (el release para Zenodo). Verificado contra el repo por Opus: el test, la línea 96 y `tools/verify/verificar_version_citada.py` (`indice_de_familias`, `clave`).*

```
Code: texto 44. Una unidad de ejecución, chica. Por favor.

- En el Codespace, git pull --rebase --autostash origin main (pull y
  push los hacés vos). Desde tu ARRANQUE del 18 nov entraron, entre
  otros, los papers v42, v43 y v44 (borrador, print y print ES) en
  docs/opus/.
- Paso (0): evaluá esto contra el repo y declará las tensiones. Si
  ninguna tiene impacto, seguí.
- El arreglo: tests/test_version_citada.py:96 tiene clavado
  `assert "v41.7" in salida`. El medidor acierta (hoy la más alta de la
  familia del print es v44). Que el test calcule la más alta de la
  familia del archivo citado en el control plantado
  (PAPER_Landscape_Driven_Device_..._print_opus.md) con
  vc.indice_de_familias(), en vez de fijarla. No toques el medidor.
- A verificar de paso, sin arreglar: que `..._print_ES_opus.md` quede
  como familia propia y no se mezcle con `..._print_opus.md` (la clave
  es base + cola). Si se mezcla, A1.PAUSA y lo reportás.
- Corré la suite completa (python -m pytest tests, en serie) y reportá
  los conteos con fecha y entorno. Esos números van a las notas del
  release (paper, Code Availability y §6.10).
- Las ramas: primero "no sé"; si aparece otra falla que no sea ésta,
  no la arregles: va aparte, como "fuera del árbol", con lo medido. Si
  tiene impacto en el paper o en el release, A1.PAUSA.
- Reporte en docs/tasks/BANDEJA_code.md. Commits nombrando archivos,
  sin la línea Claude-Session.
```
