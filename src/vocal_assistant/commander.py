# src/vocal_assistant/commander.py
import logging
import subprocess
import yaml
from datetime import datetime
from pathlib import Path
from typing import Optional, Callable

logger = logging.getLogger(__name__)


class CommandExecutor:
    """Charge les commandes depuis un fichier YAML et les exécute."""

    def __init__(self, config_path: str = None):
        if config_path is None:
            config_path = (
                Path(__file__).parent.parent.parent / "config" / "commands.yaml"
            )
        self.commands = self._load_commands(config_path)
        self._special_actions = {"tell_time": self._tell_time}

    def _load_commands(self, path: str) -> list:
        with open(path, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f)
        return data.get("commands", [])

    def _tell_time(self, tts_callback: Optional[Callable] = None):
        now = datetime.now().strftime("%H heures %M")
        message = f"Il est {now}"
        logger.info(message)
        if tts_callback:
            tts_callback(message)

    def execute(self, text: str, tts_callback: Optional[Callable] = None):
        """Cherche une commande correspondant au texte et l'exécute."""
        text_lower = text.lower()
        for cmd in self.commands:
            if cmd["pattern"] in text_lower:
                logger.info(f"Commande détectée : {cmd['pattern']}")
                action = cmd["action"]
                if action == "shell":
                    try:
                        subprocess.Popen(cmd["value"], shell=True)
                        if tts_callback:
                            tts_callback(f"J'exécute : {cmd['pattern']}")
                    except Exception as e:
                        logger.error(f"Erreur exécution : {e}")
                        if tts_callback:
                            tts_callback("Désolé, je n'ai pas pu lancer cette commande")
                elif action in self._special_actions:
                    self._special_actions[action](tts_callback)
                else:
                    logger.warning(f"Action inconnue : {action}")
                return  # On exécute la première correspondance trouvée

        # Si aucune commande trouvée
        logger.info("Aucune commande reconnue")
        if tts_callback:
            tts_callback("Je n'ai pas compris la commande")
