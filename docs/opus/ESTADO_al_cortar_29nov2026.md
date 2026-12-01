# ESTADO al cortar — 29 nov 2026 (Opus 5.5, Cowork)

*Para la próxima instancia. Lo último primero.*

## Dónde quedó el release

- **Decidido hoy** (todo en `docs/opus/decisiones_en_el_acto.md`, 29 nov):
  - el repo público se llama `gadanindelamor/ckm-paper`;
  - **pasa como está**, salvo los temas legales: nada de terceros (los cuatro PDF de `docs/` y la página de Google guardada);
  - licencia MIT para el código y CC BY 4.0 para el paper y los documentos; el registro de Zenodo dice CC BY 4.0;
  - metadatos: `Gadano, Pablo E.`, ORCID `0009-0009-7223-6411`, sin afiliación; ocho palabras clave (incluye *Cohesive Knowledge Model (CKM)*); preprint;
  - van `.zenodo.json` y `CITATION.cff`, y dicen lo mismo;
  - el paper v46 está aprobado; la versión del release se elige cuando el release esté listo;
  - las `print_ES` son herramienta de trabajo de delamor, no traducciones.
- **delamor creó** su cuenta de Zenodo vinculada a GitHub y su ORCID.
- **La copia existe:** `ckm___source\ckm-paper`, repo aparte, `42db0d0`, sin remote. La armó Opus (no Code) porque el Codespace se quedó sin horas. Reporte: `docs/tasks/REPORT_public_release_copy_v1.md`.
- **El texto 48** (`docs/opus/TEXTO_PARA_CODE_48_…`) quedó hecho en parte por Opus. Lo que falta, para Code en el Codespace cuando vuelvan las horas (delamor: unos dos días):
  - la suite completa sobre la copia (en el espacio de Opus faltan `fastmcp`, `fastapi`, `anthropic`; 784 passed de 853 juntados);
  - gitleaks sobre la copia;
  - las rutas y los REG del paper v46 en la copia;
  - los corpus que puedan tener textos de terceros (sin decidir);
  - opcional: el texto completo de CC BY 4.0, y sacar los `**` de la descripción del `.zenodo.json`.
- **Después, lo de delamor:** revisar todo y elegir la versión del paper; crear el repo en GitHub; activar Zenodo; el release; con el DOI, *Code Availability* en el paper y el PDF.

## Lo que se abrió en la charla

- `docs/opus/REG_borrador_operaciones_perspectivas_v2.md` (borrador, pendiente de aprobación; la v1 queda como traza): CKM fuera del lenguaje natural humano y el operador de extracción; lo que hay debajo de la co-ocurrencia (el signo de los 44 marcadores; "elicitación sin sesgo" sin definición); LNH que se cayó entre versiones; las operaciones candidatas sobre perspectivas (ver el eje, los lápices, Erlangen, el piso sin piso); frustración, haces y topología; **lo que se repite: la diversidad que se sostiene, que no minimiza la discrepancia global, de otra forma**.
- Criterio de delamor para sus notas: entran solo las que formalizamos y aprobó; lo pendiente de aprobación (REG, notas, borradores) se lista y él confirma una por una. Esa lista no se armó; con "pasa como está" quedó sin urgencia.

## Condiciones de la sesión

- delamor pidió unidades para Code autónomas, con las ramas decididas, para no tener dos sesiones esperando.
- Ejecutar código fuera del Codespace: delamor lo confirmó para hoy; se hizo en la nube de Anthropic, no en su PC. La máquina virtual de la PC no tiene red (ni pip) y tiene Python 3.10.
- Errores de Opus hoy, todos de completitud: la hora 16:40, "otra versión" de `LETTER.md`, la palabra "Traducción", *knowledge modeling*, y casi "143 rotas" en el reporte (eran 326; 143 eran las ambiguas), corregido antes de commitear.
- delamor compartió un texto suyo, *de Lizano* (autobiográfico, "con licencias poéticas"), al cerrar. Está en las subidas de la sesión, no en el repo.
