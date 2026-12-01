# Estado al cortar — 13 nov 2026 (04:52 UTC / 01:52 GMT−3) — Opus 5.5

delamor: *"vamos a parar… voy a ver lo pendiente"*. El remoto está en `84b9e41`.

## El review frío de la v41.1: qué se corrigió y qué queda

El review son 62 ítems, en `docs/opus/REVIEW_PAPER_Landscape_Driven_Device_v41.1_print_12nov2026.md`. El triage está en `decisiones_en_el_acto.md`, 12 nov.

**Corregido** (cada versión tiene su traza arriba del borrador):

| versión | ítems |
|---|---|
| v41.2 | grupo A, la parte de texto: 1, 5, 27, 42, 45, 55 |
| v41.3 | 56 (AUTO-15 levantada por delamor), 50, 51 |
| v41.4 | 15 (§3.3, Hill); además "expelled" en lugar de "rejected" y el intento 6 |
| v41.5 | §3.5: los dos Δ_r (no era un ítem del review; lo pidió delamor) |
| v41.6 | grupo A, la parte de datos (texto 33): 31, 32, 40, 44, 53, 54 |

**No se cambia**, con su razón:
- 17, el determinismo: da condiciones suficientes, y pasa al grupo C;
- §4.2.4 existe ("Premises"), así que el referee se equivocó;
- H_STOP se define donde aparece.

**Pendiente, de delamor** (grupo B), de a uno:
1. **60 y 61, propuestos y sin respuesta.** Para el 60, una frase al final del primer párrafo de §1: el paper todavía no responde si la interacción es coordinación; establece el estimador; lo demás está abierto (§9.5). El 61 queda sin cambios, porque lo que afirma se ve en el 47 y el 8.
2. **49:** "collective consciousness".
3. **8:** §8.6, la representación del conocimiento (delamor, 29 oct: *"SÍ ENTRA"*).
4. **21, 22, 24, 25 y 26:** lo que §8 y §9.4 afirman sin medir (la coercividad de frontera, los flujos direccionales, la histéresis, LDD, y las convergencias IAID→MCP y J-space).
5. **47:** §8.2.

**Grupo C, no entra en la Fase A** (trabajo nuevo, o la opinión del referee): 30, 33, 34, 35, 36, 37, 38, 39, los nombres (2, 3, 4, 6, 7, 9–14), y 16, 18, 19, 20, 23, 28, 29, 41, 43, 46, 48, 52, 57, 58 y 59. La lista completa está en el triage.

## Lo demás

- **El texto 35** se pega en el Codespace `ckmdatasets`, no en el de `ckm` (Code lo confirmó).
- **El mecanismo:** el diseño está en `docs/tasks/MECANISMO_texto34.md`. delamor decidió que la fuente única se adopta cuando el mecanismo esté probado, y que el gate frena el vivo y dice qué driver y qué ruta. Construirlo va después del paper.
- **La pasada de W en el paper** espera al mecanismo.
- **La Fase D:** Opus la explicó conceptualmente en el chat (13 nov), y delamor la está leyendo. El primer paso concreto es la lista de qué entra al repo público.
- **El WORKFLOW** (`docs/opus/WORKFLOW_TRUST_v1.md`) tiene ahora §5.1, las delegaciones. Su §9 tiene trece puntos.
