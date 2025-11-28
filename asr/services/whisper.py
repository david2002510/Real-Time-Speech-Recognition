from asr.services.whisper_load import WhisperLoad
import whisper
from pathlib import Path
import gc
import torch


class Whisper:
    """
    Transcribe from a audio to text using WhisperLoad to load the model
    """
    def __init__(
        self,
        model_name: str = "medium",
        device: str = "cuda"
    ) -> None:
        
        self.loader = WhisperLoad(model_name=model_name,device=device)
        self._model: Optional[whisper.Whisper] = self.loader.model
        self.device = device

    def transcribe(self,audio_path: str | Path,language : str = "es") -> str:
            """
            Transcribe from a audio to text using WhisperLoad to load the model
            input -> None
            output -> str
            """
            self.audio_path = Path(audio_path).resolve()
            if not self.audio_path.exists():
                raise FileNotFoundError(f"El archivo no existe: {audio_path}")

            result = self._model.transcribe(str(self.audio_path),language=language)
            return result["text"]

    def unload(self) -> None:
        """
        Liberate VRAM from the.
        """
        if self._model is not None:
            del self._model
            self._model = None
            gc.collect()
            if self.device == "cuda":
                torch.cuda.empty_cache()



