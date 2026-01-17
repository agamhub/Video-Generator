"""
Audio Processor - Modul untuk mengelola dan memanipulasi audio/musik pada video.
Mendukung: Ganti musik, fade in/out, loop musik, blending audio, dll.
"""

import os
import numpy as np
from moviepy import AudioFileClip, CompositeAudioClip


class AudioProcessor:
    """Kelas untuk memproses dan memanipulasi audio pada video."""
    
    @staticmethod
    def replace_background_music(video_clip, music_path, volume=0.7, fade_in=0.5, fade_out=1.0):
        """
        Mengganti audio original video dengan musik background baru.
        
        Args:
            video_clip: VideoFileClip yang akan diedit
            music_path: Path ke file musik (mp3, wav, m4a, dll)
            volume: Volume musik (0.0-1.0, default 0.7)
            fade_in: Durasi fade in dalam detik (default 0.5)
            fade_out: Durasi fade out dalam detik (default 1.0)
        
        Returns:
            Video clip dengan audio baru atau video original jika ada error
        
        Example:
            >>> processor = AudioProcessor()
            >>> video = VideoFileClip("video.mp4")
            >>> new_video = processor.replace_background_music(video, "music.mp3", volume=0.8)
        """
        if not music_path or not os.path.exists(music_path):
            print(f"⚠️ File musik tidak ditemukan: {music_path}")
            return video_clip
        
        try:
            # Hapus audio original
            video_without_audio = video_clip.without_audio()
            video_duration = video_clip.duration
            
            # Load musik background
            music = AudioFileClip(music_path)
            
            # Jika musik lebih pendek, loop musik
            if music.duration < video_duration:
                print(f"🔄 Meloop musik (durasi musik: {music.duration:.2f}s, durasi video: {video_duration:.2f}s)...")
                music = AudioProcessor._loop_audio(music, video_duration)
            
            # Potong musik sesuai durasi video
            music = music.subclipped(0, video_duration)
            
            # Terapkan efek audio
            music = music.with_volume(volume)
            if fade_in > 0:
                music = music.audio_fadein(fade_in)
            if fade_out > 0:
                music = music.audio_fadeout(fade_out)
            
            # Gabungkan
            final = video_without_audio.with_audio(music)
            print(f"✓ Musik berhasil diganti: {os.path.basename(music_path)}")
            return final
            
        except Exception as e:
            print(f"❌ Error saat mengganti musik: {e}")
            return video_clip
    
    @staticmethod
    def blend_audio(video_clip, music_path, voice_volume=0.3, music_volume=0.7):
        """
        Mencampur audio original (suara) dengan musik background.
        Berguna untuk tetap menjaga suara original tapi menambah musik latar.
        
        Args:
            video_clip: VideoFileClip dengan audio original
            music_path: Path ke file musik background
            voice_volume: Volume suara original (0.0-1.0)
            music_volume: Volume musik background (0.0-1.0)
        
        Returns:
            Video clip dengan audio yang sudah di-blend
        
        Example:
            >>> processor = AudioProcessor()
            >>> video = VideoFileClip("video.mp4")
            >>> blended = processor.blend_audio(video, "music.mp3", voice_volume=0.4, music_volume=0.6)
        """
        if not video_clip.audio or not music_path or not os.path.exists(music_path):
            print("⚠️ Video harus memiliki audio original untuk blending!")
            return video_clip
        
        try:
            video_duration = video_clip.duration
            
            # Ambil audio original dan atur volume
            original_audio = video_clip.audio.with_volume(voice_volume)
            
            # Load musik dan atur durasi
            music = AudioFileClip(music_path)
            if music.duration < video_duration:
                music = AudioProcessor._loop_audio(music, video_duration)
            music = music.subclipped(0, video_duration).with_volume(music_volume)
            
            # Gabungkan kedua audio
            blended_audio = CompositeAudioClip([original_audio, music])
            
            final = video_clip.with_audio(blended_audio)
            print(f"✓ Audio berhasil di-blend dengan: {os.path.basename(music_path)}")
            return final
            
        except Exception as e:
            print(f"❌ Error saat blending audio: {e}")
            return video_clip
    
    @staticmethod
    def remove_audio(video_clip):
        """
        Menghapus semua audio dari video.
        
        Args:
            video_clip: VideoFileClip
        
        Returns:
            Video clip tanpa audio
        """
        try:
            final = video_clip.without_audio()
            print("✓ Audio berhasil dihapus")
            return final
        except Exception as e:
            print(f"❌ Error saat menghapus audio: {e}")
            return video_clip
    
    @staticmethod
    def adjust_volume(video_clip, volume=0.7):
        """
        Mengatur volume audio video.
        
        Args:
            video_clip: VideoFileClip dengan audio
            volume: Volume level (0.0-1.0)
        
        Returns:
            Video clip dengan volume yang sudah disesuaikan
        """
        if not video_clip.audio:
            print("⚠️ Video tidak memiliki audio")
            return video_clip
        
        try:
            new_audio = video_clip.audio.with_volume(volume)
            final = video_clip.with_audio(new_audio)
            print(f"✓ Volume audio diatur ke {volume * 100:.0f}%")
            return final
        except Exception as e:
            print(f"❌ Error saat mengatur volume: {e}")
            return video_clip
    
    @staticmethod
    def _loop_audio(audio_clip, target_duration):
        """
        Helper function untuk meloop audio hingga mencapai durasi target.
        
        Args:
            audio_clip: AudioFileClip yang akan di-loop
            target_duration: Durasi target dalam detik
        
        Returns:
            Audio clip yang sudah di-loop
        """
        loops_needed = int(target_duration / audio_clip.duration) + 1
        looped_audio = CompositeAudioClip([audio_clip] * loops_needed)
        return looped_audio


class MusicLibrary:
    """Kelas untuk mengelola library musik."""
    
    def __init__(self, music_folder_path):
        """
        Inisialisasi music library.
        
        Args:
            music_folder_path: Path ke folder yang berisi file musik
        """
        self.music_folder = music_folder_path
        self.supported_formats = ('.mp3', '.wav', '.m4a', '.aac', '.ogg')
        self.available_music = self._scan_music_folder()
    
    def _scan_music_folder(self):
        """Scan folder musik dan buat list musik yang tersedia."""
        music_list = {}
        
        if not os.path.exists(self.music_folder):
            print(f"⚠️ Folder musik tidak ditemukan: {self.music_folder}")
            return music_list
        
        for filename in os.listdir(self.music_folder):
            if filename.lower().endswith(self.supported_formats):
                full_path = os.path.join(self.music_folder, filename)
                music_list[filename] = full_path
        
        print(f"✓ Ditemukan {len(music_list)} file musik")
        return music_list
    
    def list_available_music(self):
        """Tampilkan daftar musik yang tersedia."""
        if not self.available_music:
            print("Tidak ada musik tersedia")
            return
        
        print("\n📚 Musik yang Tersedia:")
        for i, name in enumerate(self.available_music.keys(), 1):
            print(f"  {i}. {name}")
    
    def get_music_path(self, music_name):
        """
        Dapatkan path musik berdasarkan nama.
        
        Args:
            music_name: Nama file musik
        
        Returns:
            Path ke file musik atau None jika tidak ditemukan
        """
        return self.available_music.get(music_name)


# Preset configurations untuk berbagai platform
PRESET_CONFIGS = {
    'instagram': {
        'music_volume': 0.7,
        'voice_volume': 0.3,
        'fade_in': 0.3,
        'fade_out': 1.0,
        'description': 'Musik dominan, suara minimal (untuk Instagram Reels)'
    },
    'tiktok': {
        'music_volume': 0.75,
        'voice_volume': 0.25,
        'fade_in': 0.2,
        'fade_out': 0.8,
        'description': 'Musik kuat, format TikTok style'
    },
    'youtube_short': {
        'music_volume': 0.6,
        'voice_volume': 0.4,
        'fade_in': 0.5,
        'fade_out': 1.5,
        'description': 'Balance musik dan suara (untuk YouTube Shorts)'
    },
    'full_voice': {
        'music_volume': 0.3,
        'voice_volume': 0.8,
        'fade_in': 0.5,
        'fade_out': 1.0,
        'description': 'Suara dominan, musik latar (untuk podcast/tutorial)'
    },
    'silent': {
        'music_volume': 0.0,
        'voice_volume': 0.0,
        'fade_in': 0,
        'fade_out': 0,
        'description': 'Hapus semua audio'
    }
}


def get_preset_config(platform_name):
    """
    Dapatkan preset config untuk platform tertentu.
    
    Args:
        platform_name: Nama platform ('instagram', 'tiktok', 'youtube_short', dll)
    
    Returns:
        Dictionary dengan konfigurasi atau None jika tidak ada
    
    Example:
        >>> config = get_preset_config('tiktok')
        >>> print(config)
    """
    config = PRESET_CONFIGS.get(platform_name.lower())
    if config:
        print(f"✓ Menggunakan preset: {platform_name} - {config['description']}")
    else:
        print(f"❌ Preset '{platform_name}' tidak ditemukan")
        print(f"   Tersedia: {', '.join(PRESET_CONFIGS.keys())}")
    return config
