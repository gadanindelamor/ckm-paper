# Glosario de códigos — primer borrador

*13 nov 2026, 03:53 UTC / 00:53 GMT−3, en `c021950`. Punto (2) del texto 34 (y del texto 30 v2). Lo escribe Code. **Es un primer borrador declarado como tal.***

**Qué es.** Las claves de una o dos letras con número que el proyecto usa como si todos supieran
qué son. Una fila por clave: la frase corta, y **dónde se amplía** (archivo y sección o función, no
línea). **No copia la fuente:** la frase alcanza para reconocer la clave, y lo demás se lee allá.

**Declarado:** es un primer borrador. Lo armé leyendo las fuentes de la columna derecha en el commit
de arriba; si una clave se usa en algún lugar que no miré, no está acá.

---

## Las familias

| clave | qué es, en una frase | dónde se amplía |
|---|---|---|
| **`Pn`** (P0, P1, P16, P23, P31, P32…) | una **pregunta** de Code, con su respuesta. Lleva `BLOQUEA` o `NO BLOQUEA` | se pregunta en `docs/tasks/BANDEJA_code.md`; se responde en `docs/tasks/DECISIONES_opus.md` y en `docs/tasks/BANDEJA_opus.md`. La regla, en `PROTOCOLO_code_continuidad_v1.md` §5 y §8 |
| **`P1`–`P4`** | las cuatro **predicciones** del modelo. **Misma letra, otra cosa** | `readme/THEORY.md`; el cierre sobre W snapshot, en `registers/REG_p1_p4_no_testeables_en_w_snapshot_v1.md`; el módulo, en `experiments/ckm_p1p4_module.py` |
| **`E1`–`E6`** | lo que Code **no decide** y Opus **escala a delamor**: principios, irreversible, semántica del modelo, marcado \[delamor], contradicción con lo registrado, abrir o abandonar una TASK | `PROTOCOLO_code_continuidad_v1.md` §5 |
| **`A1`–`A5`** | los pasos del protocolo AWARENESS: pausa, traza, corrección, silencio, registro. `A1.PAUSA` es detenerse **en pregunta** (desde el 13 oct; antes se decía "Alto") | `readme/AWARENESS.md`; el cambio de nombre, en `PROTOCOLO_code_continuidad_v1.md` §10 |
| **`I1`–`I5`** | los invariantes **propuestos** de la regla TRUST del CKM. El que más se cita es `I5`: el paso 3 no se automatiza, y su equivalente mecánico es **detenerse** | `registers/REG_regla_ckm_trust_v1.md` §3; el código, `services/ckm_trust_rule.py` |
| **`AUTO-n`** | en el paper: un momento en que se notó y se resistió un automatismo de escritura. Es traza, no retórica. Una `AUTO-n` vieja **no se reescribe**: lleva una nota fechada | el paper, §3.9 y su Apéndice A (`docs/opus/PAPER_Landscape_Driven_Device_v41.5_print_opus.md`) |
| **`R01`–`R17`** | las reglas **declaradas** del modelo | `readme/THEORY.md`; el consolidado, `registers/META_REG_consolidado_v6.md` (el de número más alto) |
| **`REG_…`** | un registro **Clase R**: vale en su marco de escritura y no se reescribe. Los nuevos nacen como borrador **afuera** de `registers/` | `registers/`; el índice vigente, el `MAPA_REG_corpus_v*.md` y el `META_REG_consolidado_v*.md` de número más alto. La regla, en `readme/CONVENTIONS.md` y `CLAUDE.md` |
| **`CPn`** | un **checkpoint** de una TASK: la unidad que se cierra con commit, ESTADO y reporte | `PROTOCOLO_code_continuidad_v1.md` §4; las TASK, en `docs/tasks/TASK_*.md` |
| **`TASK_…`** | el pedido largo a Code, con sus CP | `docs/tasks/TASK_*.md` |
| **texto `n`** (texto 28, 30 v2, 34…) | el pedido a Code en forma de bloque corto, numerado y fechado. Una versión nueva **reemplaza entera** a la anterior (v2, v3, v3.1) | `docs/opus/TEXTO_PARA_CODE_<n>_*.md` |
| **Fases `A`–`E`** | las fases del cierre: el paper (A), …, el release en un repo público nuevo (D) | `docs/opus/PLAN_de_cierre_paper_repo_release_06nov2026.md` |
| **Clase `T`** / **Clase `R`** | `tmp_`: lo efímero, que se puede borrar. `REG_`: el registro, que no se toca | `readme/CONVENTIONS.md` |
| **`M.M.`** | *mentiris morieris*. No habla de la verdad: pide que **no haya distancia entre lo declarado y lo hecho**. En un instrumento: declarar qué **no** compara | `TRUST_INSTRUCTIONS.md`; la forma operativa, en `docs/opus/decisiones_en_el_acto.md` (10 nov) y el paper §3.4 |
| **`NEWTON`** | un reporte es un juicio **fechado**: una divergencia encontrada después no lo vuelve mentira, lo fecha. Los reportes se agregan, no se reescriben | `docs/opus/decisiones_en_el_acto.md` (10 nov); el paper §3.9 |
| **`ZERO_SHOT` / `CONTINUA`** | el modo de una corrida de IAP, que **es** la decisión de limpiar o no `_state` | el ARRANQUE de cada caso; `iap_chatroom/run_dir.py` (el oneshot) |
| **`W_base` / `W_mixta`** | los dos corpus con los que se mide: cooperativo y adversarial | `docs/defs/DEFS_CKM_estado_actual_v21.md` |
| **`D_ckm`, `Δ_r`, `N_eff`, `W`** | objetos del modelo, no códigos. Van en el otro glosario | `docs/indice/GLOSARIO_terminos_objetos_v1.md` |

## Las claves que significan dos cosas

Van acá porque es lo que el texto 30 v2 pidió marcar:

| clave | las dos cosas | cómo se distinguen |
|---|---|---|
| **`P`** | `Pn` = pregunta de Code (P0–P32 hoy). `P1`–`P4` = las predicciones del modelo | por el contexto y por el número: las predicciones son **sólo** 1 a 4 y aparecen con THEORY o con los REG; las preguntas aparecen con `BLOQUEA`/`NO BLOQUEA` y en la BANDEJA. **El solapamiento es real en P1–P4** |
| **`R`** | `R01`–`R17` = reglas declaradas. `REG_` = registro Clase R. También "Clase R" | la primera lleva número de dos dígitos; las otras, prefijo |
| **`A`** | `A1`–`A5` = AWARENESS. `Fase A` = la fase del paper | "Fase" delante |
| **`D`** | `Fase D` = el release. `D_ckm` = la medida. `D12`, `A24`, `E7` = corpus | "Fase" delante; el subíndice; los corpus son letra + número |
| **`C`** | `Fase C`. `CPn`. `C1`/`C6c` = etiquetas de corridas viejas en los REG | el prefijo |

## Lo que este borrador no tiene

- **Las claves de los REG viejos** (`C6c`, `v8n`, `v8h`, `S1`, `S2-C0`): son nombres de corridas y
  de corpus, no una familia con regla. Si hacen falta, salen de `registers/MAPA_REG_corpus_v*.md`.
- **Las etiquetas epistémicas del paper** (verified, implemented, proposed, open, uncertain,
  admissible): están en el paper §3.8 y no son códigos cortos.
- **Nada de lo que no esté en las fuentes de la columna derecha.**
