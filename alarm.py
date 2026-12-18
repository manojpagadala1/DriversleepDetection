"""Non-blocking repeating audio alarm using pygame."""
from pathlib import Path

try:
    import pygame
except ImportError:
    pygame = None

class Alarm:
    def __init__(self, sound_path):
        self.available = False
        self.playing = False
        if pygame is None:
            print("WARNING: pygame unavailable; audio alert is disabled.")
            return
        try:
            pygame.mixer.init()
            path = Path(sound_path)
            if path.exists():
                self.sound = pygame.mixer.Sound(str(path))
                self.available = True
            else:
                print(f"WARNING: Alarm file not found: {path}")
        except Exception as exc:
            print(f"WARNING: Could not initialize audio: {exc}")

    def start(self):
        if self.available and not self.playing:
            self.sound.play(loops=-1)
            self.playing = True

    def stop(self):
        if self.available and self.playing:
            self.sound.stop()
            self.playing = False

    def close(self):
        self.stop()
        if self.available:
            pygame.mixer.quit()
