# BeGame — Peace Prayer

A 2D space shooter game controlled by **head and mouth movements** via webcam, built on the custom **BE Framework** for AI device/context/event orchestration.

---

## Architecture Overview

```
workspace/
└── begame/                      ← Python package root
    ├── berun.py                 ← Main entry point (BE Framework)
    ├── requirements.txt
    │
    ├── peace_prayer/            ← Game module
    │   ├── app.py               ← Standalone game entry point
    │   ├── game.py              ← Game loop (pygame)
    │   ├── player.py            ← Player sprite
    │   ├── enemy.py             ← Enemy sprites
    │   ├── missile.py           ← Projectiles
    │   ├── shield.py            ← Shield power-ups
    │   ├── price.py             ← Score collectibles
    │   ├── stationplatform.py   ← Landing platforms
    │   ├── background.py        ← Scrolling background
    │   ├── backgroundlayer.py   ← Parallax layers
    │   ├── controlpanel.py      ← HUD / stats overlay
    │   ├── ai_visiondevice.py   ← MediaPipe head/mouth tracker
    │   ├── camera.py            ← Threaded webcam capture
    │   ├── webcam.py            ← Webcam wrapper
    │   ├── video.py             ← Video playback
    │   ├── events.py            ← Custom pygame events
    │   ├── constants.py         ← Screen size, resource paths
    │   ├── globals.py           ← Mutable game state globals
    │   └── res/                 ← Assets (sprites, sounds, video)
    │
    └── be/                      ← BE Framework
        ├── enviroment/          ← Enviroment (universe) class
        ├── contexts/            ← Game context wiring
        ├── calls/               ← Event / Function / Request handlers
        │   └── requests/        ← OpenAI & ElevenLabs API handlers
        ├── devices/             ← Device abstractions (camera, vision, TTS…)
        ├── dyncode/             ← Dynamic import & class-merging utilities
        └── utils/               ← Logging, math, string helpers
```

---

## Controls

| Input | Action |
|---|---|
| Head tilt left / right | Move player horizontally |
| Mouth open | Fire missile |
| `ESC` | Quit |
| `ENTER` | Start / restart |
| `SPACE` | In-game action |

---

## Requirements

- Python **3.10+** (uses `asyncio.TaskGroup`)
- Webcam (for AI vision input)

---

## Instalación con entorno virtual (recomendado)

Ejecutar **desde `c:\DATA\DEV\AIDEV\workspace\`** (directorio padre de `begame/`):

### Windows — CMD

```bat
begame\setup_venv.bat
```

### Windows — PowerShell

```powershell
# Permitir scripts si es necesario:
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned

.\begame\setup_venv.ps1
```

### Manual

```bat
cd c:\DATA\DEV\AIDEV\workspace

python -m venv begame\venv
begame\venv\Scripts\activate       :: CMD
# .\begame\venv\Scripts\Activate.ps1  (PowerShell)

pip install -r begame\requirements.txt
```

---

## Running the Game

**Important:** run from the `workspace/` parent directory so that `begame` is importable as a package.
Activar el venv antes de ejecutar.

```bat
:: Activar venv (CMD)
begame\venv\Scripts\activate

:: Ejecutar
python -m begame.peace_prayer.app      :: juego directo
python -m begame.berun                 :: juego vía BE framework
```

---

## BE Framework

The `be/` package is a lightweight AI orchestration framework with three pillars:

| Pillar | Class | Responsibility |
|---|---|---|
| **Enviroment** | `Enviroment` | Universe that binds all components |
| **Context** | `PeacePrayerGameContext` | Game-specific setup and event wiring |
| **Devices** | `Device` subclasses | Pluggable I/O units (camera, vision, TTS, chatbot…) |

Events and functions are mediated by `CallManager` → `EventCallbackHandler` / `FunctionCallHandler`. External AI calls go through `RequestHandler` subclasses (`OpenAIHandler`, `ElevenLabsHandler`).

---

## Key Game Events (pygame USEREVENT)

| Constant | Trigger |
|---|---|
| `ADD_ENEMY` | Spawn new enemy |
| `ADD_PRICE` | Spawn collectible |
| `ADD_SHIELD` | Spawn shield power-up |
| `ADD_PLATFORM` | Spawn landing platform |
| `FIRE_MISSILE` | Player fires |
| `MISSILE_SUCCESS` | Missile hit enemy |
| `ENEMY_DEAD` | Enemy destroyed |
| `MOUTH_OPENED / MOUTH_CLOSED` | AI vision mouth state |
| `TURN` | Player direction change |

---

## Environment Variables

| Variable | Used by |
|---|---|
| `OPENAI_API_KEY` | `openaihandler.py` |
| `ELEVENLABS_API_KEY` | `elevenlabshandler.py` |
