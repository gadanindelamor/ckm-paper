# Estado al cortar — 27 nov 2026 (Opus 5.5)

*Corte por el límite de uso, a pedido implícito de delamor (aviso del 90%). Lo más nuevo; el detalle está en `decisiones_en_el_acto.md`, 27 nov.*

## Hecho hoy
- Repo: los archivos de sin PC (19–21 nov) verificados por SHA-256 y commiteados; traza pasada a `decisiones_en_el_acto.md`.
- Paper: v44 (intentos 3 y 4), v45 (apéndices y glosario; suite del 27 nov), **v46** (ocho tools MCP). La v46 es el borrador vigente. La última aprobada sigue siendo la v41.7; la del release la aprueba delamor al final, después de revisar todo.
- Code: texto 44 (el test de versión citada, suite en verde) y texto 45 (gitleaks sobre toda la historia, sin claves del proyecto; README y CHANGELOG a la v45).
- `docs/tasks/TASK_public_release_repo_v1.md`, con el agregado de la página de Google en la lista C.

## En curso
- **Code, texto 46:** el inventario del repo público (unidad 1 de la TASK). Medido hasta ahora: 53 rutas en el repo, más el .sql del IAC que no se redistribuye; 15 REG, los 15 en `registers/` (el 16 de la TASK fue un doble conteo de Opus); el verificador de rutas lee sólo lo que va entre backticks (límite declarado); un cuarto PDF de terceros, de 30 MB, la página de Google impresa, va a C; cero patrones de claves en los cuatro PDF.

## Lo que sigue
1. Leer el reporte del texto 46 (`docs/tasks/REPORT_public_release_inventory_v1.md`).
2. Las cuatro preguntas a delamor, de a una: el nombre del repo público; la lista B; los metadatos (autor, ORCID, palabras clave); la licencia.
3. La unidad 2 de la TASK (la copia sin historia, con CITATION.cff y .zenodo.json).
4. Pendientes chicos para Code: P38 ya hecho (16 nov, corregido por Code); arreglar el verificador de rutas para que lea sin backticks, si se decide.

## Actualización al cerrar (después de `ab67818`)
- **Texto 46 cerrado** (Code, `ab67818`): `docs/tasks/REPORT_public_release_inventory_v1.md`. A 504 archivos (16 MB), B 497, C 15, D 598 ("no sé"). Lo citado por el paper está en A, salvo `docs/tasks/TRACKING_serie2_caso3_18nov2026.html`, que **Opus decidió pasar a A** por la regla de la TASK (todo lo citado entra). Los 15 REG están en A. Son cuatro los PDF de terceros; el de 30 MB es la página de Google impresa. Hay 144 referencias rotas, 82 de ellas desde `registers/` y `docs/defs/` hacia B.
- **Pregunta 1 a delamor, abierta:** el nombre del repo público. Opciones propuestas: `gadanindelamor/ckm-paper`, `gadanindelamor/cohesive-knowledge-model`, `gadanindelamor/ckm-release`.
- **Después:** la pregunta 2 (la lista B, teniendo en cuenta las 82 referencias desde registers/ y defs), revisar la lista D, y las preguntas 3 y 4.

