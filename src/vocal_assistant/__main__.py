# src/vocal_assistant/__main__.py
import logging
import sys
from pathlib import Path
from .assistant import VocalAssistant


def main():
    logging.basicConfig(
        level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
    )
    # Chemin du modèle par défaut : model/ à la racine du projet
    model_path = (
        Path(__file__).parent.parent.parent / "model" / "vosk-model-small-fr-0.22"
    )
    if not model_path.exists():
        logging.error(
            f"Modèle Vosk introuvable dans {model_path}. Téléchargez-le et placez-le ici."
        )
        sys.exit(1)

    assistant = VocalAssistant(str(model_path))
    assistant.run()


if __name__ == "__main__":
    main()
