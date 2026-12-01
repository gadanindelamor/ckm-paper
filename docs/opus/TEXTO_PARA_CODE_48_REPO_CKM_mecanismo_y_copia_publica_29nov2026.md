# Texto para Code — 48 — repo ckm — el mecanismo y la copia pública, autónomo — 29 nov 2026 (Opus 5.5)

*De dónde viene: `docs/opus/decisiones_en_el_acto.md`, las seis entradas del 29 nov (16:10 en adelante). El repo público `gadanindelamor/ckm-paper` pasa como está, salvo temas legales; nada de terceros; MIT para el código y CC BY 4.0 para el paper y los documentos; los metadatos de la pregunta 3. Este texto incluye al 47: si ya lo corriste, la unidad 1 se salta.*

*Cómo está armado (delamor, 29 nov): para que corra solo, sin que Opus ni Code queden esperando. Cada rama ya está decidida. Seguí de una unidad a la siguiente; frená sólo donde dice A1.PAUSA.*

```
Code: texto 48. Tres unidades seguidas, autónomas. Por favor.

PREVIO
- En el Codespace, git pull --rebase --autostash origin main (pull y
  push los hacés vos). Leé las entradas del 29 nov de
  docs/opus/decisiones_en_el_acto.md. Lo que dicen reemplaza a las
  listas A/B/C/D y al punto 4 de la unidad 2 de
  docs/tasks/TASK_public_release_repo_v1.md.
- Ramas, en todo el texto: "no sé" primero; lo que no entra en ninguna
  rama se anota aparte y se sigue.

UNIDAD 1 — el mecanismo (sondeo). Si ya corriste el texto 47, saltala.
- python3 tools/mecanismo/correr.py --momento todas, sobre el árbol de
  hoy. El reporte lo escribe el script en docs/indice/.
- No se corrige, no se mueve ni se borra nada. Lo que salga es
  información, no tarea.
- Si una comparación no corre: no revisada, y seguí. Si el script
  falla entero: anotalo y pasá a la unidad 2 igual (el mecanismo no
  es condición de la copia).
- En BANDEJA_code.md: qué comparaciones encontraron algo, cuántos
  hallazgos, y cuáles caen en los cinco archivos de terceros.
- Única pausa de esta unidad: si aparece un secreto o un texto de
  terceros fuera de los cinco ya conocidos, anotalo; no frena la
  unidad 2, pero ese archivo NO entra a la copia y va al reporte.

UNIDAD 2 — la copia (ejecución). Fuera de este repo; no se publica.
1. Carpeta nueva: /workspaces/ckm-paper. Si ya existe, no la pises:
   usá /workspaces/ckm-paper_2 y decilo.
2. Contenido: los archivos trackeados de HEAD (git archive HEAD), tal
   como están. Menos los cinco de terceros:
     docs/ANÁLISIS DE ESTABILIDAD ... LASALLE.pdf
     docs/Spike-timing-dependent_plasticity.pdf
     docs/Thermodynamic phase transitions ... Springer Nature Link.pdf
     docs/cofound_colectorjustificacion de sesgo de estructura W con teoremas.pdf
     docs/hopfield distribución de tamaños de cuenca - Buscar con Google.html
   Menos lo que la unidad 1 haya marcado como secreto o de terceros.
   No se arreglan referencias rotas, no se mueve nada de lugar.
3. Licencias: LICENSE queda (MIT). Agregá LICENSE-CC-BY-4.0 con el
   texto oficial (legalcode) de creativecommons.org. Si no se puede
   bajar: un archivo corto con el nombre de la licencia y el enlace
   https://creativecommons.org/licenses/by/4.0/legalcode, y anotalo.
4. README.md de la copia, sólo tres cambios:
   - la línea **Status**: paper v46;
   - la línea **Paper**: sólo la versión inglesa,
     docs/opus/PAPER_Landscape_Driven_Device_v46_print_opus.md (print)
     y ..._v46_borrador_opus.md (draft); sin la versión en español;
   - la línea **License**: "MIT for the code (LICENSE); CC BY 4.0 for
     the paper and documents (LICENSE-CC-BY-4.0)".
   Nada más del README.
5. .zenodo.json:
     "title": el título del paper v46 (su primera línea, sin "# ");
     "upload_type": "publication", "publication_type": "preprint";
     "creators": [{"name": "Gadano, Pablo E.",
                   "orcid": "0009-0009-7223-6411"}]   (sin affiliation);
     "description": el primer párrafo del Abstract de la v46;
     "keywords": ["Hopfield networks", "energy landscape",
       "basin of attraction", "inverse Simpson index",
       "diversity estimator", "co-occurrence networks",
       "knowledge modeling", "Cohesive Knowledge Model (CKM)"];
     "license": "cc-by-4.0"; "access_right": "open".
   Si la documentación de Zenodo pide otro identificador de licencia,
   usá el que pide y anotalo. Validá que sea JSON.
6. CITATION.cff (cff-version 1.2.0): mismo título, autor
   (family-names: Gadano, given-names: "Pablo E.",
   orcid: https://orcid.org/0009-0009-7223-6411), mismas palabras
   clave, license: [MIT, CC-BY-4.0], type: software (el único que
   admite y que sirve). Validalo con cffconvert --validate si se
   instala; si no, anotalo.
7. Verificá que .zenodo.json y CITATION.cff digan lo mismo en título,
   autor, ORCID y palabras clave. Si difieren, corregí el que no
   coincida con este texto.
8. git init en la copia, un solo commit:
   "ckm-paper: copia inicial desde gadanindelamor/ckm <sha de HEAD>".
   Sin remote. No se crea nada en GitHub, no se pushea la copia.

UNIDAD 3 — la copia, medida (sondeo)
- La suite completa en la copia, en serie, con fecha y entorno. Si
  algo falla por un archivo que no entró (los de terceros), es dato:
  anotalo, no lo arregles.
- gitleaks sobre la copia (--redact). Si aparece algo que no sea de
  los ya conocidos: A1.PAUSA, con la ruta, sin copiar el valor.
- Las rutas y los REG que cita el paper v46: que existan en la copia.
- Tamaño total, archivos de más de 50 MB (GitHub avisa) y de más de
  100 MB (GitHub rechaza).
- "No sé" declarado: si algún corpus de texto de experiments/ o
  process/ contiene textos de terceros. Listá los corpus y su origen
  si está escrito; no decidas.

REPORTE
- docs/tasks/REPORT_public_release_copy_v1.md: lo que sí, lo que no y
  lo que no sé, unidad por unidad. Resumen en BANDEJA_code.md.
- Commits en este repo nombrando archivos, sin la línea
  Claude-Session. Al final, A1.PAUSA.
```
