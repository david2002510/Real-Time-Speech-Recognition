import whisper
from pathlib import Path
from typing import Optional

class WhisperLoad:
    """
    Load the whisper model for RTSR

    input -> model_path, device, compute_type

    output -> WhisperLoad
    """

    def __init__(
        self,
        model_name: str = "small",
        device: str = "cuda",
        compute_type: str = "float16",
    ) -> None:
        self.device = device
        self.compute_type = compute_type
        self._model: Optional[whisper.Whisper] = None
        self.model_name = model_name


    @property
    def model(self) -> whisper.Whisper:
        """
        Carga el modelo solo la primera vez que se accede a él.
        """
        if self._model is None:
            self._model = whisper.load_model(self.model_name,download_root="asr/models").to(self.device)
        return self._model



