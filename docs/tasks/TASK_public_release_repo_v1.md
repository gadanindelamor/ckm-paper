# TASK — el repo público del release (Zenodo) — v1 — 27 nov 2026 (Opus 5.5)

*De dónde viene: el plan de cierre (`docs/opus/PLAN_de_cierre_paper_repo_release_06nov2026.md`), fase D, con el camino A del 11 nov (delamor: este repo queda privado para siempre; el release va a "un repo nuevo limpio… desde una copia curada y sin historia"). delamor, 27 nov: "antes del release, tener todo preparado"; "podés armar la task". Va después del texto 45 (secretos y documentación): lo que encuentre el escaneo de secretos condiciona lo que entra.*

*Agregado el 27 nov, 08:45 UTC, después del texto 45 (`3d9356b`): la lista C nombra todo lo descargado de terceros, también la página de Google guardada, que es el único archivo donde gitleaks encontró algo (dos strings que Google sirve a cualquier browser, no claves del proyecto). En toda la historia no hay ningún `.env`.*

*Lo que Opus verificó en el repo al escribirla (27 nov, HEAD `19088d6`): 1.608 archivos trackeados; las 54 rutas y los 16 REG que cita el paper v45 existen todos en el repo (el único que no está es el `.sql` del IAC, que no se redistribuye y tampoco está trackeado); no hay `CITATION.cff` ni `.zenodo.json`; la `LICENSE` es MIT; hay tres PDF de terceros en `docs/`; el paper nombra `gadanindelamor/ckm` en dos lugares (Code Availability y la referencia a los Working Reports), y ése es el repo privado.*

## La regla que manda

**Todo lo que el paper cita como fuente entra.** Quien lea el paper tiene que poder abrir cada ruta citada en el repo público. Lo demás entra sólo si delamor lo decide. Lo que no se puede redistribuir no entra.

## Unidad 1 — sondeo: la lista (Code; sólo leer y medir)

Un archivo `docs/tasks/REPORT_public_release_inventory_v1.md` que clasifique cada archivo trackeado en una de cuatro listas:

- **A — entra, porque el paper lo cita o lo necesita para correr:** `services/`, `iap_chatroom/`, `tracking/`, `tools/` (lo que el paper o la suite usan), `tests/`, `experiments/` (los drivers y resultados citados), `registers/`, `process/` (las condiciones congeladas y lo que se cita), `docs/defs/` (la declaración de extracción v2), `pyproject.toml`, `LICENSE`, `README.md`, `CHANGELOG.md`, y el paper aprobado en su versión print. Con el script que ya tenés para las rutas, verificar que **las 54 rutas y los 16 REG que cita el paper v45** queden en A.
- **B — lo decide delamor** (no entra hasta que diga que sí): `docs/opus/` (el proceso, con citas de delamor), `docs/tasks/` (la BANDEJA y las TASK), `docs/work_reports/` (los Informes de Trabajo, que el paper cita como fuente primaria), `docs/paper/` (versiones viejas), `docs/indice/`, `TRUST_INSTRUCTIONS.md`, `readme/AWARENESS.md` y el resto de `readme/`, `CLAUDE.md`, `LETTER.md`, `fuente/`, el paper en castellano.
- **C — no entra:** todo lo descargado de terceros (no se puede redistribuir): los tres PDF de `docs/`, la página de Google guardada `docs/hopfield distribución de tamaños de cuenca - Buscar con Google.html` (la única con strings que gitleaks marca, texto 45), y todo texto de otro autor que se encuentre; `.claude/`, `logs/`, `scripts/keepalive.sh` y los archivos de estado sueltos en la raíz que nada cite (`monitor_trajectory.jsonl`, `baseline_d_ckm.*`); y todo lo que el texto 45 marque como secreto o dudoso.
- **D — no sé:** lo que no se pueda decidir leyendo. Va con lo leído al lado. Es una respuesta válida.

Además, dos mediciones:

1. **Referencias que se rompen:** los archivos de A que nombran rutas que quedan en B o en C. La lista, con archivo y línea. No se arreglan acá.
2. **El tamaño:** cuántos archivos y cuántos MB tiene A, y los archivos de más de 10 MB.

Ramas: "no sé" primero; lo que caiga fuera de las cuatro listas va aparte. Si algo de A contiene un secreto o un texto de terceros, A1.PAUSA.

## Las preguntas para delamor (después de la unidad 1, una por vez)

1. **El nombre del repo público.** Hace falta para *Code Availability* y para la referencia de los Working Reports, que hoy dicen `gadanindelamor/ckm`, que es el privado.
2. **La lista B,** ítem por ítem. Recomendación de Opus: que entren `docs/work_reports/` (el paper los cita como fuente primaria) y `registers/` con todo lo que citan. El resto de B es proceso: va si delamor quiere que el método se vea entero.
3. **Los metadatos:** el nombre del autor tal como va a figurar (en el paper dice "Pablo E. Gadano, gadanin.delamor, Independent researcher"), si tiene ORCID, y las palabras clave.
4. **La licencia:** sigue siendo MIT, salvo que delamor diga otra cosa.

## Unidad 2 — ejecución: la copia (Code; después de las respuestas)

1. Armar la copia en una carpeta nueva del Codespace, **fuera de este repo**, con `git init`. Sin historia: un solo commit inicial con la lista A más lo que delamor aprobó de B.
2. Agregar `CITATION.cff` y `.zenodo.json` con los metadatos aprobados: título, autor, versión, licencia, resumen (el primer párrafo del abstract del paper aprobado), palabras clave y el enlace al repo. Zenodo usa `.zenodo.json` cuando están los dos: tienen que decir lo mismo.
3. Un README para el público: qué es, cómo se corre la suite, dónde está cada cosa que cita el paper, qué no se redistribuye y cómo se obtiene.
4. Arreglar en la copia las referencias rotas de la unidad 1: o la ruta entra, o la mención se declara como "en el repositorio de trabajo, no publicado".
5. Correr la suite completa en la copia, en serie, con fecha y entorno.
6. Verificar en la copia que las 54 rutas y los 16 REG del paper existen.

**No se crea nada en GitHub ni se publica nada.** La copia queda en el Codespace hasta el paso de delamor.

## Lo que hace delamor (con su cuenta; nadie más puede)

1. Revisar todo y aprobar la versión del paper (decisión del 27 nov).
2. Crear el repo público en GitHub, con el nombre elegido. Code sube la copia cuando él lo indique.
3. En Zenodo: entrar (o crear la cuenta), vincular GitHub y activar el repo público.
4. Hacer el release en GitHub. Zenodo lo archiva y le da el DOI. Tiene que ser un release, no sólo un tag, y el repo tiene que ser público.
5. Con el DOI: *Code Availability* en el paper (repo, tag y DOI), la versión final y el PDF.

## Fuera

- Este repo no se toca: queda privado, con toda su historia.
- No se reescribe la historia de nada.
- No se decide el contenido de B sin delamor.
- arXiv queda para después de Zenodo, si delamor lo quiere.
