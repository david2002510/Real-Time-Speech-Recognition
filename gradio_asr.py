import gradio as gr
from asr.services.whisper import Whisper


def transcribir_audio(audio_file):
    """
    Función que Gradio llamará con el audio del micrófono.
    Devuelve el texto transcrito.
    """
    if audio_file is None:
        return ""

    # Crear instancia de Whisper
    w = Whisper(model_name="medium",device="cuda")

    # Transcribir
    texto = w.transcribe(audio_file)

    # Liberar VRAM
    w.unload()

    return texto


# Crear la interfaz con gradio
with gr.Blocks() as interface:
    gr.Markdown("## Transcripción de audio en tiempo real con Whisper")
    
    with gr.Row():
        mic = gr.Audio(sources="microphone", type="filepath", label="Graba tu voz")
    
    output_text = gr.Textbox(label="Texto transcrito", lines=5)

    mic.change(fn=transcribir_audio, inputs=mic, outputs=output_text)

# Lanzar la app
interface.launch()


