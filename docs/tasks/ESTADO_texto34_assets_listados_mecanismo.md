# ESTADO — texto 34: relevar, los listados y el mecanismo

*Última escritura: 13 nov 2026, 04:17 UTC / 01:17 GMT−3. Lo escribe Code.*

**La unidad del texto 34 ((1) + (2) + (3)) está cerrada.** A1.PAUSA al final del (3), como pide el
texto (P16).

| punto | qué | commit | dónde quedó |
|---|---|---|---|
| **(0)** | el texto contra el repo: **6 tensiones**, ninguna cambia lo pedido; `P33` NO BLOQUEA | `17fa6c9` | `docs/tasks/BANDEJA_code.md`, entrada ARRANQUE |
| **(1)** | relevar los assets; 4 scripts guardados | `60b6f63` | `docs/indice/ASSETS_code_v1.md`, `tools/verify/` (+ `README.md`) |
| | el reporte parcial del (1) | `c021950` | la BANDEJA |
| **(2)** | los cuatro listados; el de scripts, **generado** | `f2d33c2` | `docs/indice/` (`FRENTES_v1`, `GLOSARIO_codigos_v1`, `GLOSARIO_terminos_objetos_v1`, `GLOSARIO_scripts_py_v1`, `README`) + `tools/verify/listar_scripts_py.py` |
| | el reporte parcial del (2) | `fc23f3f` | la BANDEJA |
| **(3)** | contrastar y el diseño del mecanismo, **sin construir** | `843a017` | `docs/tasks/MECANISMO_texto34.md` |

**Qué espera, y de quién:**

- **de delamor:** si la fuente única se adopta, porque cambia **dónde** se escriben las cosas
  (`E1`), y porque el gate de los vivos frena una corrida (§12 del diseño);
- **de Opus:** las dos citas por línea vencidas que la DEFS v21 heredó (`docs/defs/` no lo edito), y
  si los listados hechos a mano se convierten en generados (el plan de construcción, pasos 4 a 6);
- **nada de Code dentro de esta unidad.**

**Lo que quedó abierto y no es de este texto:** el **texto 33** (los seis ítems de datos del review
de la v41.1) sigue sin ejecutarse — tensión 1 del (0), `P33`.

**Lo que no se tocó, como pide el texto:** el código del instrumento, `registers/`, el paper y las
DEFS. Ningún vivo. A pytest no se le pasó nada que no sea `tests/`. Nada se borró: todo lo de hoy
son archivos nuevos, más las entradas al final de la BANDEJA.

---

## Después del A1.PAUSA: la prueba de generación (pedido de delamor del 13 nov)

**delamor decidió dos cosas** (13 nov, después del reporte de la unidad):

1. **la fuente única, símil la Config, se adopta *después* de que el mecanismo esté probado**, y
   pidió *"pruebas de generación de textos comparados con los actuales"*;
2. **el gate del vivo: frena y declara qué driver y qué ruta.** De acuerdo. Queda como el paso 9 del
   plan, **sin construir**.

**Hecho, commit `fb0646a`:** el viaje `.md` → `fuente/*.toml` → generado → comparado.
**137 de 140** líneas de tabla y de título vuelven idénticas; las 3 pérdidas son los títulos de las
secciones sin tabla; 79 líneas de prosa que la fuente no lleva. Costo del viaje: **0,40 s**.
El reporte entero, en `docs/tasks/REPORTE_generacion_textos_texto34.md`; dónde quedó cada archivo,
en su §5.

**Lo que la prueba cambió en el repo:** la fila de **T(W) / `frac_neg`** del glosario de objetos
estaba **mal** y la desmintió la columna medida del generador: `frac_neg` no está en `services/` ni
en `iap_chatroom/`. Corregida, y dicho en la §6 de ese archivo.

**Qué espera, y de quién:** la adopción de la fuente, de **delamor**, y según su propia condición,
después de más pruebas — las que faltan están nombradas en el reporte §3 ("no probado"): un `.md`
que nadie escribió pensando en filas, una fuente redactada y no migrada, y el envejecimiento.
