# REPORT — la copia pública, el mecanismo y la suite (texto 48, hecho por Opus) — 29 nov 2026

*Opus 5.5 (Cowork), no Code. El Codespace quedó sin horas (delamor, 29 nov: "faltan 2 días aprox."), y delamor confirmó que Opus hiciera las tres unidades del texto 48 por otro camino: la copia, con operaciones de archivos en la máquina virtual de la PC de delamor; el mecanismo y la suite, en el espacio de Opus en la nube de Anthropic, no en la PC. Lo que sí, lo que no y lo que no sé.*

---

## Unidad 2 — la copia (primero, porque el mecanismo y la suite corren sobre ella)

**Lo que sí:**
- **Dónde:** `C:\Users\pgada\ckmexperience\ckm___source\ckm-paper` (al lado de `ckm`, no adentro; el git de `ckm` no la ve). No `/workspaces/ckm-paper`, porque no había Codespace.
- **Repo aparte:** `git init -b main`, un solo commit, `42db0d0`, *"ckm-paper: copia inicial desde gadanindelamor/ckm a416245"*. **Sin remote**: 0 remotes. No se creó nada en GitHub.
- **Contenido:** `git archive` de `a416245` menos los cinco de terceros (los cuatro PDF de `docs/` y la página de Google guardada). 1.613 archivos de `ckm` → 1.616 en la copia (+3), 85 MB.
- **Licencias:** `LICENSE` (MIT) queda. `LICENSE-CC-BY-4.0` agregado.
- **README:** sólo tres líneas (Status: paper v46; Paper: sólo la versión inglesa, print y borrador v46; License: MIT para el código y CC BY 4.0 para el paper y los documentos).
- **`.zenodo.json`:** título del paper v46; `upload_type: publication`, `publication_type: preprint`; creador `Gadano, Pablo E.` con ORCID `0009-0009-7223-6411`, sin afiliación; descripción: el primer párrafo del Abstract de la v46; las ocho palabras clave; `license: cc-by-4.0`; `access_right: open`. JSON válido.
- **`CITATION.cff`:** `cff-version 1.2.0`, `type: software`, mismo título, autor (family-names Gadano, given-names "Pablo E.", orcid como URL), mismo abstract, mismas palabras clave, `license: [MIT, CC-BY-4.0]`.
- **Coinciden** título, ORCID y las ocho palabras clave entre los dos archivos (verificado por script).

**Lo que no:**
- **`LICENSE-CC-BY-4.0` quedó corto** (rama del texto 48): las dos redes (la máquina virtual y la nube) rechazan `creativecommons.org` (403 del proxy), y PyPI y npm tampoco están alcanzables desde ninguna de las dos. El archivo tiene el nombre de la licencia, qué cubre cada una, el enlace al legalcode y el copyright. El texto completo se puede agregar con "Add license" de GitHub al crear el repo.
- **`cffconvert --validate` no corrió:** no se pudo instalar (sin PyPI).

**Lo que no sé:**
- **La descripción del `.zenodo.json` arrastra `**` de markdown** del paper; en Zenodo se verían como asteriscos. No lo toqué.
- Si Zenodo acepta `cc-by-4.0` tal cual como identificador: es el que usa su vocabulario según lo que vi; no lo verifiqué contra la API.

## Unidad 1 — el mecanismo, sobre la copia

`python3 tools/mecanismo/correr.py --momento todas`, en la copia, en `42db0d0`, Python 3.13.18, 2 CPUs. Reporte: `docs/indice/REPORTE_mecanismo_20261129T174224Z.md` (traído a este repo).

| # | compara | código | lo que dice |
|---|---|---|---|
| 1 | rutas citadas en .md | 1 | 1.726 rutas, 326 rotas, 143 ambiguas |
| 2 | citas `archivo.py:N` | 1 | 461 revisadas, 21 vencidas |
| 3 | escritura al importar | 1 | |
| 5 | docstring contra código | 0 | nada |
| 7 | lo que el paper cita como verificable | 1 | 44 afirmaciones: 28 verificadas, **2 divergentes**, 14 sin comando |
| 8 | versión citada | 1 | 792 citas, 109 vencidas |
| 9 | tests que leen algo sin trackear | 0 | nada |
| 10 | escrituras con ruta fija | 1 | 88 .py, 6 con ruta fija |
| 12 | el repo público en frío | 2 → 0 | ver abajo |

- **Las dos divergentes de la 7** son las del margen exacto (`margen_rango_14W`: el mapa espera −0.361, el JSON da −0.373; `margen_bdb98f5b`: espera −0.064897, da −0.065339). El propio `fuente/afirmaciones.toml` lo dice en su nota (Opus, 14 nov): el esperado se dejó con el valor de la v41.7 *"para que la comparación 7 lo encuentre"*. La v46 dice −0.373 y −0.065339 en §7; el −0.064897 sigue en un apéndice, con su nota. Es información conocida, no un hallazgo nuevo.
- **La 12** salió con 2 la primera vez por un permiso de git del lado de Opus (`safe.directory` sobre `.git`), no por el repo. Corrida otra vez sola (`--solo 12`): código 0. `REPORTE_frio_20261129T174338Z.md`: en el clon y en la copia, la 7, la 9 y la 10 **coinciden**. No instaló dependencias (no dice nada sobre `pyproject.toml`).
- **Hallazgos sobre los cinco de terceros:** ninguno; no están en la copia.
- **Secretos o textos de terceros nuevos:** el mecanismo no busca secretos; gitleaks no corrió (abajo).

## Unidad 3 — la copia, medida

**La suite** (`python3 -m pytest tests -q`, en serie, 29 nov 17:44–17:45 UTC, Python 3.13.18, pytest 9.1.1, numpy 2.5.3, scikit-learn 1.9.1, 2 CPUs; log traído a este repo):

- **853 tests juntados, 15 archivos que no se pudieron importar.** 784 passed, 23 failed, 6 skipped, 7 xfailed, 48 errors, en 18 s. El 27 nov en el Codespace: 1.203 passed.
- **65 de los problemas son módulos que faltan** en el espacio de Opus: `fastmcp` (37), `fastapi` (21), `anthropic` (7). Están declarados en `iap_chatroom/requirements.txt`, no en `pyproject.toml`. Sin PyPI no se pudieron instalar.
- **4 fallas que no son de módulos:** 3 en `tests/test_corpus_del_repo_A3.py` y 1 en `tests/test_node_extractor_cp0.py`, que lo dice: *"medido contra 1.9.0, corre 1.9.1"*. **No sé** si las tres de A3 vienen de lo mismo (es mi inferencia, sin verificar).
- **Conclusión:** este entorno no reproduce la suite. La suite completa de la copia queda para el Codespace, cuando vuelvan las horas.

**No hecho:**
- **gitleaks sobre la copia:** no está instalado en ningún lado y no se puede bajar. Queda para el Codespace. (El texto 45 ya lo corrió sobre toda la historia de `ckm`: sólo los dos strings de la página de Google, que no está en la copia.)
- **Las rutas y los REG del paper v46 en la copia:** no las corrí aparte; la comparación 1 del mecanismo las incluye en sus 326 rotas, sin separar las del paper.
- **Tamaños:** total 85 MB; no medí archivos de más de 50 MB uno por uno.
- **Corpus con textos de terceros:** no listado. Sigue como "no sé".

## Lo que queda en la PC

- `ckm___source\ckm-paper` (la copia, limpia, en `42db0d0`).
- `ckm___source\ckm-paper_transfer.tar.gz` (47 MB): la copia comprimida que se usó para pasarla a la nube. Es un archivo de paso; no se borró (MOVER NO BORRAR).

**A1.PAUSA.**

---

# REPORT — segunda parte: lo mismo, hecho por Code en el Codespace — 1 dic 2026

*Code (Opus 5), `3c20915`. **No reescribe nada de arriba:** la primera parte es lo que hizo Opus el
29 nov por otro camino, y queda tal cual. Esto es la ejecución del texto 48 en el Codespace, con las
horas de vuelta. Lo que sí, lo que no y lo que no sé, unidad por unidad.*

**Hay dos copias, y son distintas.** La de Opus: `ckm___source\ckm-paper` en la PC, commit `42db0d0`,
desde `a416245`. La mía: `/workspaces/ckm-paper`, commit `c0c8532`, desde `3c20915` (5 commits
después). **Cuál va al release lo elige delamor**, junto con la versión del paper. Ninguna tiene
remote y ninguna se pusheó.

## Unidad 1 — el mecanismo, sobre el árbol de hoy

`python3 tools/mecanismo/correr.py --momento todas`, en `d7b17d9`, Python 3.12.1, 2 CPUs.
Reporte: `docs/indice/REPORTE_mecanismo_20261201T055049Z.md`.

**Lo que sí:** 9 comparaciones corrieron. La 2 (461 citas, 21 vencidas), la 3 (3 .py que escriben o
corren al importarse), la 5 (nada), la 7 (44 afirmaciones: 28 verificadas, 2 divergentes, 14 sin
comando), la 8 (803 citas en 343 archivos, 57 vencidas), la 9 (nada), la 10 (6 escrituras con ruta
fija), la 12 (prueba en frío, código 0).

**Lo que no:**
- **La comparación 1 se cortó.** `verificar_rutas_en_md.py:161` hace `(RAIZ / ruta).exists()`; con una
  ruta absoluta queda la ruta tal cual, y `PermissionError: … '/root/run/ckm-paper'`. Esa ruta la
  citan los cuatro `.md` que entraron el 29 nov en `process/copia_publica_29nov2026/docs/indice/`:
  es la máquina de la nube donde corrió Opus. **No se corrigió** (el texto 48 lo prohíbe en esta
  unidad). Consecuencia: **no hay conteo de rutas rotas de este árbol**; el último vale para la copia
  de Opus (326 rotas de 1.726).
- Las comparaciones 4, 6 y 11 no existen como script.

**Lo que no sé:** nada nuevo. Las 2 divergentes de la 7 son el control a propósito de
`fuente/afirmaciones.toml` (14 nov), los mismos números que midió Opus.

**Los cinco de terceros:** 0 menciones en el reporte entero. Ningún secreto ni texto de terceros
nuevo; el mecanismo no busca secretos. La única pausa de la unidad no se disparó.

## Unidad 2 — la copia

**Lo que sí:**
- **Dónde:** `/workspaces/ckm-paper` (no existía; no hizo falta `_2`). Fuera de este repo.
- **Contenido:** `git archive HEAD` de `3c20915` menos los cinco de terceros. **1.632 → 1.630**
  archivos (−5 +3), **90 MB** de árbol. Verificado contra `git ls-tree -r HEAD`: la diferencia es
  exactamente esos cinco menos y los tres nuevos; y byte a byte, **el único archivo distinto del
  original es `README.md`**.
- **Licencias:** `LICENSE` (MIT) sin tocar; **`LICENSE-CC-BY-4.0` con el legalcode oficial completo**,
  18.657 bytes, sha256 `9ba9550a…429411`, bajado de `creativecommons.org` (HTTP 200). **Cierra el
  "quedó corto" de la primera parte.**
- **README, tres líneas y nada más** (verificado con `diff`): Status `paper v46`; Paper sólo la
  inglesa (print y borrador v46); License, MIT para el código y CC BY 4.0 para el paper y los
  documentos.
- **`.zenodo.json`:** JSON válido, con el título y el primer párrafo del Abstract **leídos del
  archivo** de la v46. **Los `**` de markdown salieron** (era el "no sé" de arriba). Y el
  identificador de licencia está **medido**: `GET zenodo.org/api/vocabularies/licenses?q=cc-by-4.0`
  devuelve `"id": "cc-by-4.0"`, `scheme: spdx`. **Cierra el otro "no sé".**
- **`CITATION.cff`:** **`cffconvert --validate` corrió** (pip funciona acá): *"Citation metadata are
  valid according to schema version 1.2.0."* **Cierra el "no corrió".**
- **Los dos dicen lo mismo:** título, ORCID, las ocho palabras clave en el mismo orden, y además el
  abstract. Verificado por script.
- **`git init -b main`, un commit:** `c0c8532`, *"ckm-paper: copia inicial desde gadanindelamor/ckm
  3c20915"*. **0 remotes.**

**Lo que encontré y no estaba pedido:** `git add -A` en la copia **saltea**
`.claude/settings.local.json`, que en `ckm` sí está trackeado. La regla no es del repo: es
`/home/codespace/.config/git/ignore:1`, el **ignore global de la máquina**. Lo agregué con `-f` y
rehice el único commit con `--amend`. **Le pasaría igual a cualquier sesión de Code en este
Codespace.**

## Unidad 3 — la copia, medida

**Lo que sí:**
- **La suite completa, en la copia:** `python3 -m pytest tests -q`, 1 dic 05:55–05:57 UTC, Python
  3.12.1, pytest 9.1.1, numpy 2.4.6, scikit-learn 1.9.0, 2 CPUs.
  **1.203 passed, 6 skipped, 7 xfailed, 0 failed**, 86,85 s. **Idéntica a la de `ckm`** (misma
  corrida hoy a las 05:47). Los 65 problemas de módulos de la primera parte **no se repiten**:
  `fastmcp`, `fastapi` y `anthropic` están acá. Las 4 fallas que no eran de módulos **tampoco
  aparecen**: eran del entorno de Opus, no de la copia.
- **Ningún archivo que no entró rompió un test.** Y la suite **no dejó nada escrito** en la copia:
  después de correrla, 0 archivos trackeados modificados y 0 sin trackear (los `__pycache__` los
  ignora el `.gitignore` del propio repo).
- **gitleaks 8.30.1 sobre la copia, con `--redact`**, de las dos formas: `gitleaks git` (el commit
  único, 79,55 MB) → **no leaks found**; `gitleaks dir` (el árbol, 83,86 MB) → **no leaks found**.
  **Nada que no sean los ya conocidos: nada, porque los dos strings vivían en la página de Google,
  que no está en la copia.** No hubo A1.PAUSA.
- **Las rutas y los REG del paper v46, en la copia** (con el verificador de la propia copia):
  - `PAPER_…v46_print_opus.md`: 40 rutas + 14 nombres sueltos, **1 rota**: `` `/ui/` ``, que **no es
    un archivo** — es el endpoint donde se sirve `iap_chatroom/ui_gradio.py` (§9.2). Es el límite del
    instrumento, no una referencia rota.
  - `PAPER_…v46_borrador_opus.md`: 64 rutas + 21 sueltos, **2 rotas**: `` `/ui/` `` y
    `docs/REG_borrador_serie2_caso0_intento3.md`. **La segunda tampoco la causó la copia: no existe
    en `ckm` tampoco**, y la cita está dentro de un bloque citado (`>`) de un review viejo, que nombra
    un borrador no aprobado; el aprobado es `registers/REG_iap_serie2_caso0_intento3_v1.md`.
  - **De los 18 nombres `REG_*` que citan las dos versiones, 17 existen en la copia**; el que falta es
    ése.
- **Tamaños:** árbol **90 MB**, con `.git` 118 MB. **0 archivos de más de 50 MB** y **0 de más de
  100 MB**. El más grande es `docs/tasks/TRACKING_serie2_caso3_18nov2026.html`, **1,89 MB**.

**Lo que no sé — los corpus con textos de terceros.** Listo y no decido:
- **135 archivos** de la copia tienen `corpus`, `textos` o `dataset` en el nombre, sin contar `.py`
  ni `.md`. Las familias, con el origen donde está escrito:
  - **`process/corpus_informes/`** (`corpus_informes.txt`, `…_paginas300.txt`): su propio `README.md`
    lo declara — 870 párrafos de los **27 informes de trabajo del proyecto**, generado por
    `experiments/corpus_informes_limpio.py`. **Es material propio.**
  - **Los corpus de los vivos de IAP** (`corpus_state.json`, `channel_messages.jsonl`,
    `device_log.jsonl` y los `.bak_*`, en `experiments/_state_*`, `iap_chatroom/_state/` y
    `process/serie2_caso0_*`): son **textos que escribieron los devices** (modelos de Anthropic,
    Groq y otros proveedores) y el device humano en el canal. Origen declarado en los REG de cada
    caso. **Si la salida de un modelo de un tercero cuenta como "texto de terceros" para publicar,
    no lo decido yo.**
  - **Los corpus sintéticos** (`boltzmann_comparison/corpus_*.json`, `corpus_natural_uniform.json`,
    `W_ckm_corpus_v2.json`): los genera un driver del repo.
  - **fourforums / IAC:** hay **30 archivos** con ese nombre, y **ninguno es el corpus**: son
    pipelines `.py`, configuraciones de pares (términos y parámetros), REG y textos de trabajo. Los
    datos viven en el Codespace `ckmdatasets`, fuera de git por la decisión del 23 oct, y su traza
    son los sha256 de `registers/REG_ckm_W_fourforums_v8n_2026-10-23.md`. **No revisé los 30 uno por
    uno**, así que no afirmo que ninguno traiga un fragmento textual de un post.
  - **`docs/tasks/APIError_Opus5s_safeguards_flagged_this_message.txt`**: no lo clasifiqué.

**A1.PAUSA.**
