# Real-Time Speech Recognition (ASR)

Sistema de reconocimiento automático del habla (ASR) en tiempo real que transcribe voz a texto mediante streaming de audio, acompañado de una interfaz web interactiva desarrollada con **Gradio**.

## 📋 Características principales

- **Transcripción en tiempo real:** Captura y procesamiento continuo de audio desde el micrófono con baja latencia.
- **Arquitectura orientada a servicios:** Lógica de reconocimiento de voz modularizada dentro de `asr/services` para separar el motor de inferencia de la interfaz.
- **Demo web interactiva:** Interfaz en `gradio_asr.py` lista para probar la transcripción en vivo desde el navegador.
- **Entorno reproducible:** Gestión de paquetes y versiones controlada mediante **Poetry** (`pyproject.toml` y `poetry.lock`).

## 🛠️ Stack tecnológico

- **Lenguaje:** Python `[3.10+]`
- **Modelo / Librería ASR:** `[Indica aquí tu motor, ej. OpenAI Whisper, Faster-Whisper, Hugging Face Transformers, Vosk...]`
- **Procesamiento de audio:** `[Indica si usas PyTorch, torchaudio, sounddevice, ffmpeg, etc.]`
- **Interfaz de usuario:** Gradio
- **Gestión de dependencias:** Poetry

## 📂 Estructura del proyecto

```text
Real-Time-Speech-Recognition/
├── asr/
│   └── services/         # Servicios y lógica principal del motor ASR
├── gradio_asr.py         # Aplicación web interactiva con streaming en Gradio
├── pyproject.toml        # Configuración del proyecto y dependencias (Poetry)
├── poetry.lock           # Versiones exactas de las dependencias
└── .gitignore            # Archivos excluidos del control de versiones
```

## 🚀 Instalación y uso

### 1. Clonar el repositorio

```bash
git clone https://github.com
cd Real-Time-Speech-Recognition
```

### 2. Requisitos previos del sistema

*(Opcional: mantén esta línea si tu modelo necesita FFmpeg para procesar audio)*
Asegúrate de tener instalado **FFmpeg** en tu sistema operativo para el correcto procesamiento de los flujos de audio.

### 3. Instalar dependencias con Poetry

Instala las dependencias definidas en `pyproject.toml` ejecutando:

```bash
poetry install
```

### 4. Ejecutar la aplicación en tiempo real

Inicia la interfaz web de Gradio con:

```bash
poetry run python gradio_asr.py
```

Abre en tu navegador la dirección local que aparecerá en la terminal (por defecto `http://127.0.0.1:7860`), concede permisos de micrófono y comienza a hablar para ver la transcripción en vivo.

## ⚙️ Configuración y parámetros

- **Idioma(s) soportado(s):** `Español`
- **Modelo utilizado:** `whisper-medium de OpenAI`
- **Dispositivo de inferencia:** `[CPU / CUDA (GPU)]`

## 📈 Posibles mejoras futuras

- `[ ]` Añadir soporte para subir archivos de audio pregrabados (`.wav`, `.mp3`).
- `[ ]` Incorporar diarización de hablantes (identificación de distintos interlocutores).
- `[ ]` Exponer el servicio de `asr/services` mediante WebSockets con FastAPI.

---

Desarrollado por **David** · [GitHub](https://github.com/david2002510 "Perfil de GitHub de david2002510")
