# Plan de cierre — paper, código, documentación y release — 6 nov 2026 (Opus 5.5)

*Pedido de delamor (6 nov): "plan de cierre paper, repo release, revisión docstrings vs código, documentación .MD, etc. Generá un doc del Plan".*

*Estado de partida, mirado el 6 nov a las 07:30 UTC en la PC de delamor:*
- HEAD = `405356e`, un commit adelante de origin;
- 1.144 archivos trackeados y 988 commits;
- ningún tag;
- el repo es privado desde el 2 nov;
- `LICENSE` es MIT (2026, gadanin delamor);
- `README.md` es del 26 oct y `CHANGELOG.md` del 8 oct;
- la BANDEJA tiene 18.897 líneas;
- `docs/opus/` tiene 119 archivos, 29 de ellos versiones del paper;
- `.env` está en el `.gitignore`;
- un grep de claves de API sobre HEAD no encontró nada; la historia no se revisó.

**Cómo se trabaja este plan.**
- Las fases van en serie, una cosa a la vez: delamor es un solo device.
- Cada fase cierra con un criterio verificable, fechado.
- Lo que es de delamor está marcado **[delamor]**. Lo demás lo decide Opus y lo registra en `decisiones_en_el_acto.md`.
- El código lo corre Code en el Codespace. En la PC sólo se leen y se editan textos.
- No se agregan frentes: lo que aparezca y no sea condición de publicación se anota en §6 y no se persigue.

---

## Fase A — El paper

El texto está cerrado: es la **v41**, confirmada por delamor el 6 nov. Sólo se corrigen errores de hecho o de número. No se agrega contenido. El intento 6 no entra (la raya está en el 5).

1. **Review frío de la v41 `_print`** (Opus, con la skill cold-referee: una instancia nueva que ve sólo el documento). Del resultado se toman sólo los errores de hecho o de número verificados contra el repo. Todo lo demás se lista y no se toca.
2. **La v41 final:** la v41 con esas correcciones, si las hay. *Code Availability* nombra el tag y el commit del release (Fase D).
3. **El PDF** desde el `_print` final **[delamor]**.
4. **El envío a arXiv:** el endorsement, la categoría y la fecha **[delamor]**.

*Criterio de cierre:* el PDF final existe, y su *Code Availability* nombra un tag que existe en el repo.

## Fase B — El código

1. **Texto 27** (Opus lo escribe; Code lo corre). Es lo que dejó abierto el vivo del intento 6, y nada de eso regula:
   - `calibrate_segment.json` entra a `ARCHIVOS_DE_ESTADO`, con un test que pruebe que el `--reset` lo preserva;
   - se persiste la duración de cada evaluación de Monitor y de COCO;
   - se persisten los contadores de extracción del rebuild.
2. **Texto 28: la revisión de docstrings contra el código** (Code; Opus escribe el texto).
   - Alcance: `services/`, `iap_chatroom/` (sin el freeze) y los scripts de `experiments/` que el paper cita en §6.9.
   - Por cada módulo, Code arma una tabla: función, qué dice el docstring, qué hace el código, coincide sí o no, línea.
   - Se corrige el docstring, no el código. Si lo que está mal es el código, A1.PAUSA para ese punto.
   - Regla: la de completitud de `readme/CONVENTIONS.md` y la del 5 nov (una anomalía conocida se declara donde se observa, fechada).
   - Las copias de `experiments/` que no son del instrumento (`monitor_service_dev`, `fabrication_service_dev`, `calibrate_W_mixta`, `exp_monitor_trajectory`, `orbit_analytics`, `ckm_p1p4_module`) se declaran en su docstring como copias, con fecha y de qué. No se mueven si algún script las importa.
3. **Lo que queda del texto 19** (`cases/`, el state_dir propio, la regla amarrete, la lista única de archivos) **queda fuera del cierre.** Ninguna afirmación del paper depende de eso. Se declara en el README como trabajo abierto.

*Criterio de cierre:* la suite completa, en serie, en verde; y la tabla del texto 28 sin divergencias abiertas, o con cada una declarada en su lugar.

## Fase C — La documentación (.md)

Texto 29, para Code. Opus revisa lo que toca al paper.

1. **`README.md`**, al día con la v41:
   - qué es CKM, en una línea sin interpretación;
   - cómo se corre la suite (`python -m pytest tests`, en serie);
   - dónde están los drivers de §6.9, los REG y las condiciones congeladas (`process/condiciones_paper_freeze_20261015/`);
   - qué no se redistribuye (el IAC), y cómo se obtiene;
   - el trabajo abierto (B.3).
2. **`CHANGELOG.md`**: del 8 oct al release, por texto para Code (13 a 28), una línea por texto.
3. **`CLAUDE.md`, `docs/BRIEF_TRUST_para_Code_v1.md` y `readme/CONVENTIONS.md`**: que no contradigan lo que hoy hace el código.
4. **`docs/defs/`**: la DEFS v21. Va lo decidido; lo que espera a delamor (REVISION_DEFS del 30 oct, §7) se marca como abierto, sin decidirlo.
5. **El histórico.** No se borra nada; se mueve con `git mv`:
   - `docs/opus/`: las versiones del paper anteriores a la v41 y los ESTADO anteriores al último van a `docs/opus/_historico/`;
   - la BANDEJA hasta el release va a `docs/tasks/BANDEJA_code_historico_hasta_<fecha>.md`, y la BANDEJA arranca de nuevo.
6. **`tests/run_tests.sh` y `tools/sync_main.ps1`** siguen sin trackear y quedan fuera del release. Lo de `run_tests.sh` ya está decidido (5 nov).

*Criterio de cierre:* el README describe el repo tal como queda en el tag, y ningún .md vivo nombra una ruta que no existe (grep de rutas contra `git ls-files`).

## Fase D — El release

> **Cambio del 11 nov 2026 (03:16 UTC / 00:16 GMT−3), decisión de delamor (camino A):** este repo queda **privado para siempre**, con todo commiteado (también lo privado y `.env`). El release del paper va a **un repo público nuevo, limpio**, armado desde una copia curada y sin historia (delamor: *"un repo nuevo limpio para el release del paper… es más sano"*). Por eso los puntos 2 y 5 de abajo pasan a ser "qué entra al repo público nuevo" y "crear y publicar el repo nuevo", y el escaneo de secretos (1) se hace sobre la copia curada, no sobre esta historia. Lo de abajo queda como estaba, como traza.

1. **Revisión de secretos sobre toda la historia** (988 commits), con una herramienta de escaneo de secretos de git (gitleaks o trufflehog), antes de hacer nada público.
   - Si aparece algo, **A1.PAUSA**: rotar la clave **[delamor]**. Reescribir la historia es E2 y es **[delamor]**.
2. **Qué es público [delamor].** El repo tiene material de proceso:
   - `docs/opus/`, con citas de delamor;
   - la BANDEJA;
   - `TRUST_INSTRUCTIONS.md` y `readme/AWARENESS.md`;
   - `process/` y `registers/`.

   **Recomendación de Opus:** publicar el repo entero tal como está. El paper cita `process/` y `registers/` como fuentes, y el método del paper es declarar las condiciones. Si algo no va, se saca antes del tag, nunca después.
3. **La corrida de la suite para el release** (Code): completa, en serie, en el commit del tag, con la fecha y el entorno (máquina, nproc, Python, numpy). Va a las release notes, como promete *Code Availability*.
4. **El tag** (por ejemplo `paper-v41`) y el release de GitHub (Code), con las release notes:
   - la suite;
   - las condiciones congeladas;
   - el SHA-256 del archivo del IAC;
   - lo que no se redistribuye.
5. **Hacer público el repo [delamor].**

*Criterio de cierre:* el tag existe, el release es público y sus notas traen la corrida de la suite con fecha y entorno.

## Fase E — Limpieza de la PC

Necesita **un solo permiso de borrado [delamor]**, sobre `ckm___source`.

1. **Los `stale-*` de `.git`** (más de 150): se borran después de verificar que no hay un git corriendo.
2. **`ckm___source/_to_delete/`** (seis archivos): se borra.

*Criterio de cierre:* `ls .git | grep -c stale` da 0, y `_to_delete/` no existe.

---

## Orden y quién

| # | qué | quién | depende de |
|---|---|---|---|
| 1 | Texto 27 | Opus escribe, Code corre | — |
| 2 | Texto 28 (docstrings contra código) | Opus escribe, Code corre | 1 |
| 3 | Texto 29 (documentación) | Opus escribe, Code corre | 2 |
| 4 | Review frío de la v41 y la v41 final | Opus | — (puede ir en paralelo con 1–3 en la sesión de Opus) |
| 5 | Secretos en la historia | Code | 3 |
| 6 | Qué es público | **delamor** | 5 |
| 7 | Suite, tag y release | Code | 4, 6 |
| 8 | Hacer público; PDF; arXiv | **delamor** | 7 |
| 9 | Limpieza de la PC | Opus, con el permiso de delamor | — |

## Lo que queda afuera, declarado

- Lo que resta del texto 19.
- La comparación con basin stability/entropy (review de GPT, P1).
- El preflight doble del caso.
- La verificación del código contra la matemática en general (§6.10 de la v41).

Se anotan y no se persiguen.
