import pygame
import os
from utils.constants import AUDIO_PATHS, AUDIO_SETTINGS

class AudioSystem:
    def __init__(self):
        pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=512)
        self.current_background_music = None
        self.sfx_cache = {}
        self.music_volume = AUDIO_SETTINGS["background_music_volume"]
        self.sfx_volume = AUDIO_SETTINGS["sfx_volume"]

    def play_background_music(self, era_name):
        if era_name not in AUDIO_PATHS:
            return
        music_path = AUDIO_PATHS[era_name]["background"]
        if self.current_background_music != music_path:
            try:
                if os.path.exists(music_path):
                    pygame.mixer.music.load(music_path)
                    pygame.mixer.music.set_volume(self.music_volume)
                    pygame.mixer.music.play(-1)
                    self.current_background_music = music_path
                    print(f"✅ Música de fundo carregada: {era_name}")
                else:
                    print(f"❌ Arquivo de música não encontrado: {music_path}")
            except pygame.error as e:
                print(f"❌ Erro ao carregar música: {e}")

    def play_sfx(self, sfx_name, era_name="prehistoric"):
        if era_name not in AUDIO_PATHS or sfx_name not in AUDIO_PATHS[era_name]:
            return
        sfx_path = AUDIO_PATHS[era_name][sfx_name]
        cache_key = f"{era_name}_{sfx_name}"
        try:
            if cache_key not in self.sfx_cache:
                if os.path.exists(sfx_path):
                    self.sfx_cache[cache_key] = pygame.mixer.Sound(sfx_path)
                else:
                    print(f"❌ Arquivo de SFX não encontrado: {sfx_path}")
                    return
            sound = self.sfx_cache[cache_key]
            sound.set_volume(self.sfx_volume)
            sound.play()
        except pygame.error as e:
            print(f"❌ Erro ao reproduzir SFX: {e}")

    def stop_background_music(self):
        pygame.mixer.music.stop()
        self.current_background_music = None

    def set_music_volume(self, volume):
        self.music_volume = max(0.0, min(1.0, volume))
        pygame.mixer.music.set_volume(self.music_volume)

    def set_sfx_volume(self, volume):
        self.sfx_volume = max(0.0, min(1.0, volume))

    def cleanup(self):
        pygame.mixer.music.stop()
        for sound in self.sfx_cache.values():
            sound.stop()
        self.sfx_cache.clear()
        pygame.mixer.quit()
