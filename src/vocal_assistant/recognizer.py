# src/vocal_assistant/recognizer.py
import json
import queue
import logging
import sounddevice as sd
from vosk import Model, KaldiRecognizer

logger = logging.getLogger(__name__)


class SpeechRecognizer:
    """Gère la capture audio et la reconnaissance vocale avec Vosk."""

    def __init__(self, model_path: str, sample_rate: int = 16000):
        self.model = Model(model_path)
        self.recognizer = KaldiRecognizer(self.model, sample_rate)
        self.recognizer.SetWords(True)
        self.sample_rate = sample_rate
        self.audio_queue = queue.Queue()
        self._stream = None

    def _audio_callback(self, indata, frames, time, status):
        if status:
            logger.warning(f"Audio status: {status}")
        self.audio_queue.put(bytes(indata))

    def start(self):
        """Ouvre le flux microphone."""
        self._stream = sd.RawInputStream(
            samplerate=self.sample_rate,
            blocksize=8000,
            device=None,
            dtype="int16",
            channels=1,
            callback=self._audio_callback,
        )
        self._stream.start()

    def stop(self):
        if self._stream:
            self._stream.stop()
            self._stream.close()

    def listen(self):
        """
        Bloque jusqu'à obtenir une phrase complète, puis retourne le texte reconnu.
        Retourne None si aucun texte.
        """
        while True:
            data = self.audio_queue.get()
            if self.recognizer.AcceptWaveform(data):
                result = json.loads(self.recognizer.Result())
                text = result.get("text", "").strip()
                if text:
                    logger.info(f"Reconnu : {text}")
                    return text
            # On ignore les résultats partiels
