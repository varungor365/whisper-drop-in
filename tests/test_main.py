import unittest
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient

from whisper_drop_in.main import app

client = TestClient(app)

@pytest.fixture(autouse=True)
def mock_model():
    with patch('whisper_drop_in.main.model'):
        # Create a mock for the WhisperModel instance
        mock_instance = MagicMock()
        
        # Mock the segment object returned by transcribe
        mock_segment = MagicMock()
        mock_segment.text = "This is a local transcription."
        
        # transcribe returns an iterator of segments and info
        mock_instance.transcribe.return_value = ([mock_segment], None)
        
        # Set the global model variable in main to our mock instance
        import whisper_drop_in.main
        whisper_drop_in.main.model = mock_instance
        yield mock_instance

def test_transcribe_audio_json():
    # We need to simulate uploading a file
    with patch('builtins.open', unittest.mock.mock_open(read_data=b"dummy audio data")):  # noqa: SIM117
        # We also need to mock os.remove since the code deletes the temp file
        with patch('os.remove'):
            response = client.post(
                "/v1/audio/transcriptions",
                files={"file": ("test.wav", b"dummy audio data", "audio/wav")}
            )
            
    assert response.status_code == 200
    assert response.json() == {"text": "This is a local transcription."}
