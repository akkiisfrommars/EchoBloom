import pyaudio
import numpy as np
from typing import Callable
import echobloom.config as config

class AudioHandler:
    def __init__(self, callback: Callable[[float], None]):
        self.callback = callback
        self.p = pyaudio.PyAudio()
        self.stream = None
        self.is_running = False

    def start(self):
        try:
            self.stream = self.p.open(format=pyaudio.paFloat32,
                                      channels=1,
                                      rate=config.AUDIO_SAMPLE_RATE,
                                      input=True,
                                      frames_per_buffer=config.AUDIO_BUFFER_SIZE,
                                      stream_callback=self.audio_callback)
            self.stream.start_stream()
            self.is_running = True
            print("Audio input started.")
        except Exception as e:
            print(f"Error starting audio stream: {e}")
            print("Please ensure you have a working microphone input.")
            self.is_running = False

    def audio_callback(self, in_data, frame_count, time_info, status):
        if not self.is_running:
            return (None, pyaudio.paContinue)
        
        audio_data = np.frombuffer(in_data, dtype=np.float32)
        # Calculate a representative value (e.g., average amplitude)
        amplitude = np.mean(np.abs(audio_data))
        self.callback(amplitude)
        return (None, pyaudio.paContinue)

    def stop(self):
        if self.stream:
            self.stream.stop_stream()
            self.stream.close()
            self.stream = None
            self.is_running = False
            print("Audio input stopped.")
        self.p.terminate()

    def is_active(self) -> bool:
        return self.is_running
