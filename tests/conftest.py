import sys
from pathlib import Path

# Ajouter le dossier src au path pour pouvoir importer vocal_assistant
src_path = Path(__file__).parent.parent / "src"
sys.path.insert(0, str(src_path))
