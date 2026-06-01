# tests/test_commander.py
import pytest
import yaml
from unittest.mock import MagicMock

from vocal_assistant.commander import CommandExecutor


# Fichier de commandes temporaire pour les tests
@pytest.fixture
def commands_config(tmp_path):
    config = {
        "commands": [
            {"pattern": "ouvre calculatrice", "action": "shell", "value": "calc"},
            {"pattern": "quelle heure est-il", "action": "tell_time"},
        ]
    }
    config_file = tmp_path / "commands.yaml"
    with open(config_file, "w") as f:
        yaml.dump(config, f)
    return str(config_file)


def test_load_commands(commands_config):
    executor = CommandExecutor(commands_config)
    assert len(executor.commands) == 2


def test_execute_shell_command(commands_config):
    executor = CommandExecutor(commands_config)
    with pytest.MonkeyPatch().context() as mp:
        mock_popen = MagicMock()
        mp.setattr("subprocess.Popen", mock_popen)
        executor.execute("ouvre calculatrice")
        mock_popen.assert_called_once_with("calc", shell=True)


def test_execute_tell_time(commands_config):
    executor = CommandExecutor(commands_config)
    tts_mock = MagicMock()
    executor.execute("quelle heure est-il", tts_callback=tts_mock)
    tts_mock.assert_called_once()
    # Vérifier que le message contient "Il est"
    args = tts_mock.call_args[0][0]
    assert "Il est" in args
