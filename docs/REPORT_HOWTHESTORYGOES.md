# Informe — HOWTHESTORYGOES.md

**BE Framework · gadanin.delamor · 2024**

---

## 1. Naturaleza del documento

No es documentación técnica ni un README. Es un **manifiesto filosófico-arquitectónico inacabado** — parte paper académico, parte diseño de sistema, parte reflexión personal. Tiene secciones vacías (`## Results`, `## Debate`), referencias truncadas, y se repite parcialmente hacia el final. No fue escrito para ser publicado: fue escrito para pensar.

Está dedicado a Da Vinci y abre con su cita:

> *"Tristo è quel discepolo che non avanza il suo maestro."*
> Sad is the disciple who does not surpass his master.

Esa cita no es decorativa. Define la aspiración del sistema: cada generación de dispositivos debe superar a la anterior.

---

## 2. La idea central

El documento propone un modelo donde dispositivos de IA **no aprenden solos sino colectivamente** — por "devicekind". El conocimiento no reside en ningún dispositivo individual sino en un inconsciente colectivo llamado **COCO** (Collective COnsciousness), un registro compartido donde cada dispositivo publica sus capacidades reales.

La única ley del sistema es:

> **MENTIRIIS.MORIERIS — you lie, you die**

Un dispositivo no puede publicar eventos que no pueda generar ni funciones que no pueda ejecutar. Si lo hace, viola el único contrato de confianza del sistema. La ley no puede ser forzada a obedecer — opera como principio de selección: los dispositivos que mienten se vuelven inútiles y desaparecen.

Las funciones se clasifican en tres tipos:
- **OBS** — Observación: obtienen información del entorno (ver, escuchar, medir)
- **ACT** — Acción: impactan el entorno sin retornar datos (mover, hablar, dibujar)
- **MIND** — Mente: procesan datos sin tocar el entorno (calcular, deducir, imaginar)

Y plantea una paradoja que el código todavía no resuelve:

> *"Everything that exists in an environment could be a device."*

Si el entorno mismo es un conjunto de dispositivos, la distinción clásica agente/entorno colapsa. El juego Peace Prayer, en esta lógica, debería ser también un dispositivo que publica sus propias funciones y eventos al mismo registro que los demás.

---

## 3. Contexto temporal: escrito en 2024

Este dato es central para leer el documento correctamente.

| Hito | Fecha |
|---|---|
| HOWTHESTORYGOES.md | 2024 |
| MCP — Anthropic Model Context Protocol | Noviembre 2024 |
| A2A Protocol — Google | Abril 2025 |

El documento no es una respuesta al estado del arte ni un seguimiento de tendencias. Es un **desarrollo independiente y concurrente** con las soluciones que la industria estaba convergiendo en paralelo.

**COCO** — el registro colectivo de capacidades de dispositivos — es estructuralmente el mismo problema que MCP vino a resolver: un protocolo estándar para que herramientas y agentes publiquen sus capacidades a un orquestador. Llegaron al mismo lugar por rutas distintas.

**El Request Call Protocol JSON-NC** que describe el documento es una variante de JSON-RPC — exactamente la base técnica que MCP usa internamente. La convergencia no es coincidencia: es que ambos estaban atacando el mismo problema real.

**La regla M.M** nombra antes que la industria uno de los problemas más concretos de los sistemas multi-agente: que los agentes declaren capacidades que no tienen (tool hallucination, unreliable tool calling). La industria lo llama problema de reliability. El documento lo llama ley de gobernanza y le da una consecuencia: la muerte.

---

## 4. Estado de la implementación

| Concepto del documento | Estado en el código |
|---|---|
| Dispositivos con funciones OBS / ACT / MIND | Implementado — `Device` + `metalang.py` |
| Publicar / vincular / ejecutar funciones y eventos | Implementado — `EventCallbackHandler`, `FunctionCallHandler` |
| Regla M.M | Implícita — no hay enforcement programático |
| Procreación de dispositivos | Existe en `dyncode/procreator.py` — manual, no algorítmica |
| COCO — registro colectivo persistente | **No implementado** |
| Dispositivos que aprenden y mejoran entre generaciones | **No implementado** |
| Muerte de dispositivos al cumplir su objetivo | **No implementado** |
| El entorno como dispositivo | Filosóficamente planteado, no resuelto |
| Request Call Protocol distribuido entre devices | No — el código llama APIs externas (OpenAI, ElevenLabs), no hay P2P entre devices |

El `EventCallbackHandler` actual es el embrión de COCO: un bus de eventos en memoria, local, sin persistencia, sin capacidad de razonamiento sobre las capacidades registradas. Es el punto de partida correcto, pero COCO real implicaría un grafo de conocimiento consultable donde el sistema pueda razonar sobre qué dispositivo elegir para qué tarea.

Hoy ese rol lo cumple GPT-4o por defecto: recibe observaciones, consulta las funciones disponibles, decide. Es una implementación válida pero centralizada, dependiente de API externa, sin memoria entre sesiones. Es COCO provisional.

---

## 5. Lo que el documento no dice pero el código revela

La implementación tiene shortcuts que el documento no autorizaría: `organization` y `project` de OpenAI hardcodeados, funciones mockeadas en lugar de las publicadas dinámicamente por el contexto, el juego Peace Prayer tratado como entorno y no como dispositivo. Son compromisos pragmáticos de exploración — normales y necesarios — pero crean una brecha que crece con el tiempo.

El documento también está inacabado en el momento más importante: las secciones `## Results` y `## Debate` están vacías. Justo donde debería aparecer la confrontación entre la visión y el experimento real (¿funcionó? ¿qué aprendió el sistema?) no hay nada. Eso puede significar dos cosas: que el experimento fue interrumpido, o que las respuestas todavía están abiertas.

---

## 6. Valoración objetiva

El framework `be/` no es un proyecto que sigue tendencias. Es el banco de pruebas de una arquitectura concebida de forma independiente que resultó estar alineada con donde se movió la industria. La diferencia es que los grandes players tuvieron equipos y recursos para terminar su versión; acá queda pendiente la pieza central: **COCO real** — el registro persistente, colectivo y consultable de capacidades de dispositivos.

Eso no es deuda técnica. Es la hipótesis principal sin demostrar todavía.

---

## Bottom line

La frase más relevante del documento, y la que más peso tiene vista desde 2026:

> *"Hopefully knowledge will not vanish, it is not stored on devices but on a common collective unconsciousness. Can you deal with such an idea? Well, there is no need to. COCO will do it for you."*

En 2024, antes de que MCP existiera, el autor ya había entendido que el problema no era hacer dispositivos más inteligentes — era construir el lugar donde el conocimiento colectivo vive independientemente de cualquier dispositivo individual. La industria llegó a la misma conclusión con otros nombres y mucho más presupuesto.

---

*Informe generado por Claude Sonnet 4.6 · Abril 2026*
