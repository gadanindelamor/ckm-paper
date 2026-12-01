# DRAFT REG — el release público: `gadanindelamor/ckm-paper` v1.0.0 y su DOI

**Borrador, fuera de `registers/`** (Clase R: los REG nuevos entran a `registers/` sólo por orden de
delamor). Escrito el **1 dic 2026, 07:41 UTC / 04:41 GMT−3** por Code (Opus 5), en el Codespace, con
el repo `ckm` en `ffcf58f`. Es el primer release público del proyecto.

---

## 1. Qué se publicó

| | |
|---|---|
| repo | **`gadanindelamor/ckm-paper`**, creado por delamor el **2026-12-01T06:22:36Z** |
| contenido | copia del árbol de `gadanindelamor/ckm` en **`ac9beb8`**, **sin historia** |
| commit único | **`36cab7b`** — *"ckm-paper: copia inicial desde gadanindelamor/ckm ac9beb8"* |
| push | 2026-12-01T07:06:04Z, rama `main` |
| público desde | entre las 07:06 y las 07:35 UTC del 1 dic (lo hizo delamor; verificado público a las 07:3x) |
| release | tag **`v1.0.0`**, publicado **2026-12-01T07:35:12Z**, `draft: false`, `prerelease: false`, sobre `36cab7b` |
| **DOI de la versión** | **`10.5281/zenodo.24709992`** |
| **concept DOI** | **`10.5281/zenodo.24709991`** (resuelve siempre a la última versión) |
| registro de Zenodo | creado **2026-12-01T07:35:19Z**, 7 s después del release |

## 2. Qué dice el registro de Zenodo, leído de su API

`resource_type`: **Preprint** (`publication`/`preprint`) · `creators`: **`Gadano, Pablo E.`**, ORCID
**`0009-0009-7223-6411`**, **sin afiliación** · `license`: **`cc-by-4.0`** · `access_right`:
**open** · `version`: `v1.0.0` · `keywords`: las **ocho** decididas el 29 nov, en orden, incluida
*Cohesive Knowledge Model (CKM)* · `description`: el primer párrafo del Abstract de la **v46**,
sin los `**` de markdown.

**Todo eso salió del `.zenodo.json` de la copia**, no se tipeó en Zenodo. El título y la descripción
los lee un script **del archivo del paper**, no de memoria.

## 3. Qué no entró, y por qué

**Cinco archivos de terceros**, por tema legal (delamor, 29 nov: *"nada de terceros"*; el repo
**pasa como está** salvo lo legal):

- `docs/ANÁLISIS DE ESTABILIDAD … LASALLE.pdf`
- `docs/Spike-timing-dependent_plasticity.pdf`
- `docs/Thermodynamic phase transitions … Springer Nature Link.pdf`
- `docs/cofound_colector…teoremas.pdf`
- `docs/hopfield distribución de tamaños de cuenca - Buscar con Google.html`

**Verificado en el árbol público, sin autenticar:** 1.633 archivos, **0 de esos cinco**, 0 PDF y
0 HTML sueltos en `docs/`.

**No se aplicó ninguna curaduría más.** Las listas A/B/C/D del inventario del 27 nov **no se usaron**:
las derogó la decisión del 29 nov. Los textos de los vivos de IAP **no son de terceros** (delamor,
1 dic).

## 4. Lo que se midió antes de publicar, y desde dónde

Todo sobre la copia, en el Codespace, 1 dic 2026, Python 3.12.1, pytest 9.1.1, numpy 2.4.6,
scikit-learn 1.9.0, 2 CPUs:

| medición | resultado |
|---|---|
| archivos | **1.633** = 1.635 de `ac9beb8` − 5 de terceros + 3 nuevos |
| diferencia con el original | **sólo `README.md`**, y sólo tres líneas; el resto, byte a byte igual |
| suite (`python3 -m pytest tests -q`) | **1203 passed, 6 skipped, 7 xfailed, 0 failed**, 87 s |
| gitleaks 8.30.1 `--redact`, modo `git` | **no leaks found** (79,59 MB, 1 commit) |
| gitleaks 8.30.1 `--redact`, modo `dir` | **no leaks found** (83,90 MB) |
| tamaño | 91 MB; **0 archivos > 50 MB** (el mayor, 1,89 MB) |
| `.zenodo.json` | JSON válido |
| `CITATION.cff` | válido según `cffconvert`, esquema 1.2.0 |
| coincidencia entre los dos | título, ORCID, abstract y las ocho palabras clave |
| `LICENSE-CC-BY-4.0` | legalcode oficial, 18.657 bytes, sha256 `9ba9550ad48438d0836ddab3da480b3b69ffa0aac7b7878b5a0039e7ab429411` |
| el mecanismo, sobre `ckm` | 9 comparaciones; reporte `docs/indice/REPORTE_mecanismo_20261201T055049Z.md` |

**La suite no escribe en la copia:** después de correrla, 0 archivos trackeados modificados y 0 sin
trackear.

## 5. Lo verificado contra terceros, no contra el propio dicho

- **Zenodo acepta `cc-by-4.0`:** `GET zenodo.org/api/vocabularies/licenses?q=cc-by-4.0` → `"id":
  "cc-by-4.0"`, `scheme: spdx`.
- **Con `.zenodo.json` y `CITATION.cff` juntos, Zenodo usa sólo el `.zenodo.json`**, y el `.cff`
  queda para el botón *Cite this repository* de GitHub (ayuda de Zenodo, artículo publicado el
  30 nov 2026, leído el 1 dic).
- **Con la integración de GitHub no se puede reservar el DOI por adelantado** (misma ayuda). Por eso
  el DOI existe **después** del release y el paper lo cita en una versión posterior.
- **El campo `doi` del `.zenodo.json` no se usa para el DOI propio:** la documentación dice
  *"we register a DOI in DataCite for your upload, **unless you manually provided us with one**"*.
  Escribir ahí el DOI de Zenodo **le impediría emitirlo**. Si se quiere referenciar, va en
  `related_identifiers`.

## 6. Lo que queda abierto

- **El paper todavía no cita el DOI.** La §*Code Availability* de la v46 dice *"available at the
  release of the repository `gadanindelamor/ckm`"*: nombra el repo **privado** y no tiene DOI. Lo
  corrige **Opus**, por decisión de delamor del 1 dic (`docs/opus/` es de Opus). **Debe citar el
  concept DOI `10.5281/zenodo.24709991`**, no el de la versión, para que no caduque.
- **Después:** rehacer la copia con el paper corregido y publicar **`v1.0.1`**; Zenodo lo archiva
  como versión nueva bajo el mismo concept DOI. *Release immutability* está activo en el repo
  (delamor), así que un release publicado no se edita: se hace uno nuevo.
- **No decidido:** si el DOI se agrega también al `README.md` de la copia, y si va como
  `related_identifiers` en el `.zenodo.json`. Lo segundo **no** debe ir como campo `doi` (§5).

## 7. Dónde está cada cosa

- **La copia de trabajo:** `/workspaces/ckm-paper` en el Codespace, con `origin` apuntando al repo
  nuevo. **No está en git de `ckm`**, y un Codespace borrado se la lleva: se rehace desde cualquier
  HEAD en minutos (`git archive HEAD` + los cinco `rm` + los tres archivos).
- **La copia anterior**, del primer armado del día: `/workspaces/ckm-paper_obsoleta_c0c8532`, sin
  borrar.
- **La copia que armó Opus el 29 nov** (`42db0d0`, desde `a416245`): en la PC de delamor,
  `ckm___source\ckm-paper`. **No es la del release**: el release salió del Codespace (delamor,
  1 dic).
- **Los reportes:** `docs/tasks/REPORT_public_release_copy_v1.md` (dos partes: Opus el 29 nov, Code
  el 1 dic) y las entradas del 1 dic en `docs/tasks/BANDEJA_code.md`.
- **El plan por pasos:** `docs/tasks/TASK_delamor_crear_ckm-paper_GUI_v1.md`.

## 8. Lo que este registro no dice (M.M.)

- **No dice que el contenido publicado sea correcto ni completo**: dice que es el árbol de `ac9beb8`
  menos cinco archivos, y que la suite y gitleaks no encontraron nada sobre él.
- **No dice que no haya material de terceros adentro**: dice que los binarios y HTML de terceros son
  los cinco que identificó Opus el 29 nov, y que los corpus de los vivos no lo son por decisión de
  delamor. **Los 30 archivos con nombre `fourforums` no se revisaron uno por uno**; ninguno es el
  corpus, que vive fuera de git.
- **No dice nada de la comparación 1 del mecanismo**, que se cortó con una ruta absoluta y por eso
  **hoy no hay conteo de rutas rotas** del árbol publicado.
