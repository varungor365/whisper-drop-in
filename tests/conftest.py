import sys
from unittest.mock import MagicMock

# Mock faster_whisper before any module imports it
mock_faster_whisper = MagicMock()
mock_faster_whisper.WhisperModel = MagicMock
sys.modules['faster_whisper'] = mock_faster_whisper
