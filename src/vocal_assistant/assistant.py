# src/vocal_assistant/assistant.py
import logging
from .recognizer import SpeechRecognizer
from .commander import CommandExecutor
from .tts import TextToSpeech

logger = logging.getLogger(__name__)


class VocalAssistant:
    def __init__(self, model_path: str, config_path: str = None, use_tts: bool = True):
        self.recognizer = SpeechRecognizer(model_path)
        self.executor = CommandExecutor(config_path)
        self.tts = TextToSpeech() if use_tts else None

    def run(self):
        logger.info("Assistant démarré. Dites 'stop' pour quitter.")
        if self.tts:
            self.tts.say("Assistant prêt")

        self.recognizer.start()
        try:
            while True:
                text = self.recognizer.listen()
                if text is None:
                    continue
                if "stop" in text.lower():
                    logger.info("Arrêt demandé.")
                    if self.tts:
                        self.tts.say("Au revoir")
                    break
                self.executor.execute(
                    text, tts_callback=self.tts.say if self.tts else None
                )
        finally:
            self.recognizer.stop()
