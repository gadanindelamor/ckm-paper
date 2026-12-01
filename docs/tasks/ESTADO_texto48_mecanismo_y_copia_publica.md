# ESTADO — texto 48: el mecanismo y la copia pública (Code, Codespace)

*Escrito el 1 dic 2026, 05:58 UTC / 02:58 GMT−3, por Code (Opus 5). Última escritura: esa.*

## Último cierre

**Las tres unidades del texto 48, cerradas en el Codespace**, en `3c20915` (la copia) y `d7b17d9`
(el mecanismo). Reporte completo: `docs/tasks/REPORT_public_release_copy_v1.md`, segunda parte
(la primera es la de Opus, del 29 nov, y no se tocó). Resumen y parciales en
`docs/tasks/BANDEJA_code.md` (tres entradas del 1 dic).

| unidad | qué | dónde quedó |
|---|---|---|
| 1 | el mecanismo sobre el árbol de hoy | `docs/indice/REPORTE_mecanismo_20261201T055049Z.md` |
| 2 | la copia | `/workspaces/ckm-paper`, repo aparte, commit `c0c8532`, 0 remotes |
| 3 | la copia, medida | suite 1203 passed / 0 failed; gitleaks sin hallazgos; 0 archivos > 50 MB |

## Lo que cerró de la primera parte

- El **legalcode completo** de la CC BY 4.0 (se pudo bajar).
- **`cffconvert --validate`**: válido contra el esquema 1.2.0.
- **`cc-by-4.0`** es el identificador que pide Zenodo (medido contra su API).
- Los **`**` de markdown** salieron de la descripción del `.zenodo.json`.
- **La suite completa de la copia**: 0 fallos. Las 23 fallas y 48 errores de la primera parte eran
  del entorno de Opus (módulos que faltaban), no de la copia.
- **gitleaks** sobre la copia: sin hallazgos, de las dos formas.

## Qué espera, y de quién

*Corregido el 1 dic, 06:10 UTC, por delamor. Las dos primeras líneas de esta sección eran dos
preguntas mías que no eran preguntas; están tachadas abajo y el A3 está en `BANDEJA_code.md`.*

- **El release sale de este Codespace** (delamor, 1 dic). **La copia es `/workspaces/ckm-paper`**,
  `c0c8532`, desde `3c20915`. La de la PC (`42db0d0`) es traza del camino del 29 nov, no una opción:
  con Opus se trabaja sobre el workspace de claude.ai.
- **Los textos de los vivos de IAP no son de terceros** (delamor, 1 dic). **No queda ningún "no sé"
  de la unidad 3.** Terceros son los cinco archivos de
  `docs/opus/decisiones_en_el_acto.md:715` (29 nov, con el confirmo de delamor), y nada más.
- **No se sigue revisando qué entra y qué no.** La definición del 29 nov cancela los grupos A/B/C/D:
  el repo pasa como está, y sólo se saca lo que es tema legal, con nombre.
- ~~De delamor: cuál de las dos copias va al release.~~ ~~De delamor: si la salida de un modelo de un
  tercero cuenta como "texto de terceros".~~ Las dos estaban decididas antes de que yo las escribiera.
- **De Opus o delamor: `P40`**, que ya no bloquea nada — la respondí con el default del ARRANQUE y el
  texto 48 la resolvía sola. Queda como traza.
- **De delamor, lo que ya estaba dicho el 27 y 29 nov:** cuál versión del paper se publica; crear el
  repo en GitHub; activar Zenodo; el release; y con el DOI, *Code Availability*.
- **Información, no tarea:** la comparación 1 del mecanismo se corta con una ruta absoluta
  (`/root/run/ckm-paper`, en los `.md` que entraron el 29 nov). Mientras siga así, **no hay conteo de
  rutas rotas de este árbol**. No se corrigió porque el texto 48 lo prohibía en esa unidad.

## Lo que no se hizo

- No se creó nada en GitHub, no se activó Zenodo, no se hizo ningún release.
- No se publicó ni pusheó ninguna de las dos copias.
- No se tocó el paper, ni `registers/`, ni `docs/opus/`.

---

## Dónde quedó el release — 1 dic 2026, 06:28 UTC / 03:28 GMT−3 (antes de reiniciar el Codespace)

*Lo que sigue lo coordina `docs/tasks/TASK_delamor_crear_ckm-paper_GUI_v1.md` (ocho CP). Esto es el
estado de esos CP, para la sesión que arranque después del reinicio.*

- **CP1, hecho por delamor:** creó `https://github.com/gadanindelamor/ckm-paper`. El nombre coincide
  con lo decidido el 29 nov. **Verificado desde acá sólo que no es público** (la API sin autenticar
  da 404; con dos controles —`ckm`, que existe y es privado, y un nombre inventado— que también dan
  404: desde afuera privado e inexistente se ven igual). Que exista lo dice delamor.
- **El token de este Codespace ve un solo repo**, `gadanindelamor/ckm` (`gh api user/repos` →
  una línea). A `ckm-paper` le contesta 404. **Por eso no se puede pushear la copia con él.**
- **CP2, en curso:** delamor creó el PAT fine-grained y lo guardó como secret del Codespace
  `CKM_PAPER_TOKEN`. **Va a reiniciar el Codespace** para que la variable entre en la sesión.
  Él mismo decidió **no pegarlo en el chat**, que es lo correcto.
- **Al volver, el primer chequeo** (sin imprimir el valor, nunca):
  `test -n "$CKM_PAPER_TOKEN" && echo presente` y, si hace falta, la **longitud**, no el valor.
- **CP3, lo próximo, y es de Code:** rehacer `/workspaces/ckm-paper` desde el HEAD de ese momento
  (ahora `53eb5f9`), correr suite y gitleaks, y pushear **un solo commit** a `main` de `ckm-paper`,
  sin historia de `ckm`. Después, los números a delamor y él chequea el repo en la GUI.
- **CP4 y siguientes, de delamor:** su revisión y **cuál versión del paper se publica** (la última
  aprobada es la v46); hacerlo público; Zenodo; el release; y con el DOI, *Code Availability*.
- **La copia de hoy (`c0c8532`, desde `3c20915`) queda obsoleta** en cuanto se haga el CP3: se rehace
  desde el HEAD de ese momento, para que el repo público no arranque con un árbol viejo.

---

## CP3 cerrado — 1 dic 2026, 07:07 UTC / 04:07 GMT−3

- **La copia está arriba.** `gadanindelamor/ckm-paper`, privado, rama `main`, **un solo commit
  `36cab7b`**, desde `ac9beb8`. Medida antes de pushear: suite 1203 passed / 0 failed, gitleaks sin
  hallazgos, 91 MB, 0 archivos > 50 MB, los dos archivos de metadatos válidos y coincidentes.
  Verificado arriba: 0 PDF y 0 HTML en `docs/`.
- **La copia local de trabajo** es `/workspaces/ckm-paper` (su remote `origin` apunta al repo nuevo).
  La anterior quedó en `/workspaces/ckm-paper_obsoleta_c0c8532`, sin borrar.
- **Para pushear desde este Codespace a un repo que no sea `ckm`** hay que vaciar la lista de
  credential helpers primero: `git -c credential.helper= -c credential.helper='…' push`. Si no, el
  helper global del Codespace contesta antes con su propio token y devuelve un **403 que parece
  falta de permiso y no lo es**.
- **Espera a delamor: el CP4**, cuál versión del paper se publica (la última aprobada es la v46).

---

## Release publicado — 1 dic 2026, 07:41 UTC / 04:41 GMT−3

**`gadanindelamor/ckm-paper` es público, con release `v1.0.0` sobre `36cab7b` y DOI.** Registro:
`docs/tasks/DRAFT_REG_release_publico_ckm-paper_v1.md`.

- **DOI de la versión:** `10.5281/zenodo.24709992`
- **concept DOI:** `10.5281/zenodo.24709991` ← **es el que cita el paper**
- CP1–CP7 de `TASK_delamor_crear_ckm-paper_GUI_v1.md`, **cerrados**.

**Qué espera, y de quién:**

- **De Opus (delamor se lo lleva el 1 dic):** la §`Code Availability` del paper, que hoy nombra el
  repo privado `gadanindelamor/ckm` y no tiene DOI. Opus edita el paper; **Code no toca
  `docs/opus/`**. Detalle y los cuatro puntos verificados, en la entrada del 1 dic 07:41 de
  `BANDEJA_code.md`.
- **De Code, después:** rehacer la copia desde el HEAD de ese momento, medirla igual que hoy y
  pushear. Los dos archivos de metadatos se regeneran solos desde el paper: no se editan a mano.
- **De delamor, al final:** publicar el release **`v1.0.1`** (los publicados no se editan:
  *release immutability* está activo).
