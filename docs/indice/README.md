# `docs/indice/` — los listados

*Creado el 13 nov 2026, punto (2) del texto 34.*

**Qué es.** Los listados que el proyecto no tenía: los frentes, y tres glosarios. Son **primeros
borradores declarados como tales**.

**La regla de cada fila** (condición de delamor, 12 nov: *"no digo volver a repetir otra fuente de
información, sino tener algo donde poder recurrir"*): una frase, y **dónde se amplía**. Una fila no
copia su fuente. Si empieza a copiarla, esa fila tiene que **salir de la fuente** — generada, no
escrita.

| archivo | qué lista | cómo se mantiene |
|---|---|---|
| `FRENTES_v1.md` | lo abierto, de quién espera, y los candidatos a abandono (propuestos, no abandonados) | a mano, por ahora: su fuente son los `.md` de estado y decisión |
| `GLOSARIO_codigos_v1.md` | las claves (`Pn`, `E1`–`E6`, `A1`–`A5`, `I1`–`I5`, `AUTO-n`, `R01`–`R17`, `CPn`, fases, `M.M.`, NEWTON) y las que significan dos cosas | a mano |
| `GLOSARIO_terminos_objetos_v1.md` | los objetos del modelo y del instrumento. Su tabla 1 son **las siete W**, y la 2 los **tres Δ_r**: es el insumo de la pasada de W del paper | a mano, sobre la DEFS v21 |
| `GLOSARIO_scripts_py_v1.md` | los `.py` trackeados (271 hoy), con qué escribe cada uno y quién lo importa | **GENERADO** por `tools/verify/listar_scripts_py.py`. No se edita: se vuelve a generar |
| `ASSETS_code_v1.md` | los assets con los que trabaja Code (punto (1) del texto 34) | a mano |

**Lo que falta, y es el punto (3) del texto 34:** que las cuatro primeras también se generen desde
una fuente única. El diseño está en `docs/tasks/MECANISMO_texto34.md`.
