# BE — Backend Execution Framework

> Framework de ejecución impulsado por IA que orquesta visión por computadora, modelos de lenguaje multimodal (LLM), síntesis de voz y control de videojuegos en un entorno event-driven unificado.

---

## ¿Qué es BE?

BE implementa un loop **Observación → Decisión → Acción (ODA)**:

1. **Observación** — Dispositivos capturan datos (cámara, micrófono, pantalla).
2. **Decisión** — Modelos de IA (GPT-4o, ElevenLabs) analizan las observaciones y eligen acciones.
3. **Acción** — El sistema ejecuta las acciones en el entorno (girar nave, disparar, TTS).

El caso de uso principal actual es controlar la nave del juego **Peace Prayer** usando:
- Inclinación de cabeza detectada por webcam (MediaPipe FaceMesh)
- Apertura de boca para disparar misiles
- GPT-4o Vision analizando frames del juego para tomar decisiones autónomas

---

## Arquitectura

```
be/
├── __init__.py              # Entry point · create_enviroment()
├── enviroment/              # Orquestador principal (Enviroment)
├── contexts/                # Contextos de ejecución (PeacePrayerGameContext)
├── calls/                   # Sistema de eventos, funciones y requests a APIs
│   └── requests/            # Handlers: OpenAI · ElevenLabs · Meta
├── devices/                 # Dispositivos abstractos (cámara, TTS, chatbot…)
├── dyncode/                 # Gestión dinámica de clases y módulos
└── utils/                   # Logging, env vars, math, plotting…
```

### Meta-lenguaje de campos

Todas las operaciones se clasifican en:

| Campo     | Observar | Actuar  |
|-----------|----------|---------|
| Vision    | observe  | show    |
| Language  | listen   | speak   |
| Sound     | hear     | yield   |
| Motion    | sense    | move    |
| Mind      | think    | reason  |

---

## Requisitos

- Python 3.10+
- Webcam (opcional — para control por gestos)
- Paquete `begame` con el juego Peace Prayer
- Claves de API: OpenAI y ElevenLabs

---

## Instalación

### 1. Clonar e instalar dependencias

```bash
git clone <repo-url>
cd be
python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux / macOS
source .venv/bin/activate

pip install -r requirements.txt
```

### 2. Instalar el paquete del juego (begame)

`begame` es un paquete separado que contiene el juego Peace Prayer.

```bash
# Si está en un directorio hermano:
pip install -e ../begame

# Si tienes el wheel:
pip install begame-*.whl
```

### 3. Configurar variables de entorno

Crea un archivo `.env` en la raíz del proyecto:

```env
OPENAI_API_KEY=sk-...
ELEVENLABS_API_KEY=...
```

> **Nota:** `openaihandler.py` tiene hardcodeados `organization` y `project` IDs.
> Si usas tu propia cuenta de OpenAI, edita `calls/requests/openaihandler.py`:
> ```python
> self.client = OpenAI(
>     api_key=os.environ.get('OPENAI_API_KEY'),
>     # organization='org-...',   # comentar o reemplazar
>     # project='proj_...',       # comentar o reemplazar
> )
> ```

### 4. Crear directorio de salida

```bash
mkdir _outputs
```

---

## Uso rápido

```python
import be

# Crear y arrancar el entorno
env = be.create_enviroment()

# El entorno inicia el loop de Pygame con el juego Peace Prayer
# y vincula todos los dispositivos y handlers
```

---

## Variables de entorno

| Variable            | Requerida | Descripción                        |
|---------------------|-----------|------------------------------------|
| `OPENAI_API_KEY`    | Sí        | Clave para GPT-4o y TTS de OpenAI  |
| `ELEVENLABS_API_KEY`| Sí*       | Clave para síntesis de voz         |

*Solo necesaria si se usa el handler de ElevenLabs.

---

## Dispositivos disponibles

| Clase         | Descripción                                      |
|---------------|--------------------------------------------------|
| `VisionFace`  | Detecta inclinación de cabeza y apertura de boca |
| `VisionHand`  | Detección de manos (MediaPipe Hands)             |
| `Camera`      | Captura de video (webcam local o RTSP remoto)    |
| `ChatBot`     | Dispositivo de chatbot en contexto               |
| `TTS`         | Texto a voz (OpenAI o ElevenLabs)                |
| `VideoGamer`  | Wrapper de control del juego                     |
| `PCCommand`   | Comandos de sistema operativo                    |

---

## Sistema de eventos y funciones

```python
# Publicar y escuchar un evento
env.events.publish('onMI_EVENTO')
env.events.bind(mi_callback, 'onMI_EVENTO')
env.events.trigger('onMI_EVENTO', arg1, arg2)

# Publicar y ejecutar una función
env.functions.publish('mi_funcion', descriptor)
env.functions.bind(mi_call, 'mi_funcion')
env.functions.run('mi_funcion', param=valor)
```

---

## Plan de puesta en marcha

Ver sección [Plan de puesta en marcha](#plan-de-puesta-en-marcha-detallado) más abajo.

---

## Plan de puesta en marcha detallado

### Paso 1 — Verificar Python y entorno virtual
```bash
python --version   # debe ser 3.10+
python -m venv .venv && .venv\Scripts\activate
```

### Paso 2 — Instalar dependencias
```bash
pip install -r requirements.txt
```
> `mediapipe` requiere Visual C++ Redistributable en Windows.
> Descárgalo desde: https://aka.ms/vs/17/release/vc_redist.x64.exe

### Paso 3 — Instalar begame
```bash
pip install -e ../begame    # ajusta la ruta según corresponda
```
Verificar: `python -c "import begame; print('OK')"`.

### Paso 4 — Configurar .env
```bash
cp .env.example .env   # o créalo manualmente
# editar con tus claves
```

### Paso 5 — Verificar imports del proyecto
```bash
python -c "import be; print('BE importado OK')"
```
Si falla, revisar que `be/` esté en `PYTHONPATH` o ejecutar desde el directorio padre:
```bash
cd ..
python -c "import be"
```

### Paso 6 — Ejecutar
```bash
python -c "
import be
env = be.create_enviroment()
"
```
Deberías ver la ventana de Pygame con el juego Peace Prayer y los overlays de dispositivos.

### Paso 7 — Control por gestos (opcional)
Asegúrate de tener una webcam conectada. La `VisionFace` la detectará automáticamente (índice `0`).

---

## Problemas frecuentes

| Problema | Causa probable | Solución |
|----------|---------------|----------|
| `ModuleNotFoundError: begame` | Paquete no instalado | `pip install -e ../begame` |
| `pygame.error: No video mode` | Sin display (headless) | Ejecutar en escritorio, no SSH sin X11 |
| `cv2.error` al abrir cámara | Cámara no disponible | Verificar índice en `Camera` o usar RTSP |
| `openai.AuthenticationError` | API key inválida | Revisar `.env` y variables de entorno |
| `mediapipe` import error en Windows | VC++ Redistributable faltante | Instalar VC++ Redist x64 |
| `_outputs` no existe | Directorio de salida faltante | `mkdir _outputs` |

---

## Tecnologías principales

- [Pygame](https://www.pygame.org/) — Motor de juego 2D
- [OpenAI API](https://platform.openai.com/) — GPT-4o Vision + TTS
- [MediaPipe](https://mediapipe.dev/) — Face Mesh y Hand detection
- [OpenCV](https://opencv.org/) — Computer vision
- [Instructor](https://github.com/jxnl/instructor) — Structured outputs para OpenAI
- [ElevenLabs](https://elevenlabs.io/) — Síntesis de voz multilingüe
