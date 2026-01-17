"""
CONTOH PENGGUNAAN - Audio/Musik pada Video Generator
Menunjukkan berbagai cara mengganti dan mengatur musik pada video
"""

from sort_video_generator import *
from audio_processor import AudioProcessor, MusicLibrary, get_preset_config

# ============================================================
# CONTOH 1: Mengganti musik dengan volume sederhana
# ============================================================
def example_simple_replace():
    """Contoh sederhana: Ganti musik dengan volume fixed"""
    print("\n" + "="*60)
    print("CONTOH 1: Mengganti Musik (Sederhana)")
    print("="*60)
    
    music_path = "/mnt/e/2026/Music/background_music.mp3"
    
    # Load video
    video = VideoFileClip("/path/to/video.mp4")
    
    # Ganti musik
    processor = AudioProcessor()
    new_video = processor.replace_background_music(
        video, 
        music_path=music_path,
        volume=0.7,          # Volume 70%
        fade_in=0.5,         # Fade in 0.5 detik
        fade_out=1.0         # Fade out 1 detik
    )
    
    print("Video siap untuk disimpan")


# ============================================================
# CONTOH 2: Mencampur suara original dengan musik
# ============================================================
def example_blend_audio():
    """Contoh: Blend suara original dengan musik (untuk narasi + musik)"""
    print("\n" + "="*60)
    print("CONTOH 2: Mencampur Suara + Musik (Blending)")
    print("="*60)
    
    music_path = "/mnt/e/2026/Music/background_music.mp3"
    
    # Load video yang sudah punya audio/narasi
    video = VideoFileClip("/path/to/video_with_narration.mp4")
    
    processor = AudioProcessor()
    blended = processor.blend_audio(
        video,
        music_path=music_path,
        voice_volume=0.6,      # Suara 60%
        music_volume=0.4       # Musik 40%
    )
    
    print("Video dengan narasi + musik siap disimpan")


# ============================================================
# CONTOH 3: Menggunakan Preset untuk Platform Tertentu
# ============================================================
def example_platform_preset():
    """Contoh: Gunakan preset konfigurasi untuk Instagram/TikTok/YouTube"""
    print("\n" + "="*60)
    print("CONTOH 3: Preset Platform (Instagram, TikTok, YouTube)")
    print("="*60)
    
    video = VideoFileClip("/path/to/video.mp4")
    processor = AudioProcessor()
    music_path = "/mnt/e/2026/Music/background_music.mp3"
    
    # Tersedia: 'instagram', 'tiktok', 'youtube_short', 'full_voice', 'silent'
    
    # ✅ Instagram Reels - Musik dominan
    config_ig = get_preset_config('instagram')
    if config_ig:
        video_ig = processor.replace_background_music(
            video, music_path,
            volume=config_ig['music_volume'],
            fade_in=config_ig['fade_in'],
            fade_out=config_ig['fade_out']
        )
    
    # ✅ TikTok - Musik sangat kuat
    config_tiktok = get_preset_config('tiktok')
    if config_tiktok:
        video_tiktok = processor.replace_background_music(
            video, music_path,
            volume=config_tiktok['music_volume'],
            fade_in=config_tiktok['fade_in'],
            fade_out=config_tiktok['fade_out']
        )
    
    # ✅ YouTube Shorts - Balance
    config_yt = get_preset_config('youtube_short')
    if config_yt:
        video_yt = processor.replace_background_music(
            video, music_path,
            volume=config_yt['music_volume'],
            fade_in=config_yt['fade_in'],
            fade_out=config_yt['fade_out']
        )


# ============================================================
# CONTOH 4: Menggunakan Music Library
# ============================================================
def example_music_library():
    """Contoh: Kelola multiple musik dari satu folder"""
    print("\n" + "="*60)
    print("CONTOH 4: Menggunakan Music Library")
    print("="*60)
    
    # Setup library musik
    library = MusicLibrary("/mnt/e/2026/Music/")
    
    # Lihat daftar musik yang tersedia
    library.list_available_music()
    
    # Gunakan musik tertentu
    music_path = library.get_music_path("background_music.mp3")
    if music_path:
        video = VideoFileClip("/path/to/video.mp4")
        processor = AudioProcessor()
        new_video = processor.replace_background_music(video, music_path, volume=0.7)


# ============================================================
# CONTOH 5: Integrasi dengan Main Video Generator
# ============================================================
def example_integrated_workflow():
    """Contoh: Workflow lengkap dengan AI + Music Replacement"""
    print("\n" + "="*60)
    print("CONTOH 5: Workflow Lengkap (AI + Musik)")
    print("="*60)
    
    # Pastikan paths sudah benar
    music_path = "/mnt/e/2026/Music/background_music.mp3"
    
    # Langkah 1: Upload videos
    uploaded_files = upload_videos(video_paths)
    
    # Langkah 2: AI analyze
    user_request = "Buat video motivasi perkembangan anak"
    edit_plan = get_editing_instructions(uploaded_files, user_request)
    
    # Langkah 3: Edit dengan musik untuk Instagram
    final_video = edit_video(
        edit_plan,
        video_paths,
        music_path=music_path,
        music_volume=0.7
    )
    
    # Langkah 4: Simpan
    final_video.write_videofile(
        "/mnt/e/2026/Video Generation/AI_Shorts_with_Music.mp4",
        fps=60,
        codec="libx264"
    )
    
    print("✓ Video dengan musik berhasil dibuat!")


# ============================================================
# CONTOH 6: Advanced - Kompositional Audio (Fade + Volume Changes)
# ============================================================
def example_advanced_audio_editing():
    """Contoh: Editing audio yang lebih advanced"""
    print("\n" + "="*60)
    print("CONTOH 6: Advanced Audio Editing")
    print("="*60)
    
    video = VideoFileClip("/path/to/video.mp4")
    processor = AudioProcessor()
    music_path = "/mnt/e/2026/Music/background_music.mp3"
    
    # Method 1: Simple replace dengan fade effects
    result1 = processor.replace_background_music(
        video,
        music_path,
        volume=0.7,
        fade_in=1.0,      # 1 detik fade in
        fade_out=2.0      # 2 detik fade out
    )
    
    # Method 2: Adjust volume setelah replace
    result2 = processor.adjust_volume(result1, volume=0.8)
    
    # Method 3: Remove all audio (tanpa musik)
    result3 = processor.remove_audio(video)
    
    print("Berbagai metode editing audio sudah dicoba")


# ============================================================
# TIPS & PANDUAN PENGGUNAAN
# ============================================================
USAGE_GUIDE = """
📋 PANDUAN PENGGUNAAN FITUR MUSIK

1. PATH MUSIK
   - Gunakan format: "/path/to/music.mp3"
   - Supported format: mp3, wav, m4a, aac, ogg
   - Jika music file lebih pendek dari video, akan di-loop otomatis

2. VOLUME SETTINGS
   - Range: 0.0 (silent) hingga 1.0 (full volume)
   - Untuk Instagram Reels: 0.7 - 0.8 (musik dominan)
   - Untuk TikTok: 0.75 - 0.9 (musik sangat keras)
   - Untuk YouTube Shorts: 0.5 - 0.7 (balance)
   - Untuk blend: voice 0.3-0.4, music 0.5-0.7

3. FADE EFFECTS
   - fade_in: Membuat musik smooth masuk (0.3-1.0 detik)
   - fade_out: Membuat musik smooth keluar (1.0-2.0 detik)
   - Set 0 jika tidak ingin fade effect

4. METODE PENGGUNAAN

   A. Replace Audio (Ganti musik sepenuhnya):
      replace_background_music(video, "music.mp3", volume=0.7)
   
   B. Blend Audio (Campur suara + musik):
      blend_audio(video, "music.mp3", voice_volume=0.4, music_volume=0.6)
   
   C. Remove Audio (Hapus semua suara):
      remove_audio(video)
   
   D. Adjust Volume (Ubah volume audio yang sudah ada):
      adjust_volume(video, volume=0.8)

5. PRESET PLATFORMS
   - 'instagram': Musik dominan (0.7), suara 0.3
   - 'tiktok': Musik kuat (0.75), suara 0.25
   - 'youtube_short': Balance (0.6 musik, 0.4 suara)
   - 'full_voice': Suara dominan (0.8), musik 0.3
   - 'silent': Hapus semua audio

6. TROUBLESHOOTING
   - ⚠️ "File musik tidak ditemukan": Periksa path musik
   - ⚠️ "Video tidak memiliki audio": Gunakan remove_audio() saja
   - ⚠️ "Musik tidak sinkron": Karena looping, pastikan musik loopable
   
7. PERFORMANCE TIPS
   - Gunakan mp3 format untuk file size lebih kecil
   - Musik 30-45 detik bagus untuk di-loop
   - Reduce quality jika proses rendering terlalu lama
"""

if __name__ == "__main__":
    print(USAGE_GUIDE)
    print("\nUntuk menjalankan contoh, uncomment salah satu function di bawah:")
    
    # Uncomment untuk menjalankan contoh:
    # example_simple_replace()
    # example_blend_audio()
    # example_platform_preset()
    # example_music_library()
    # example_integrated_workflow()
    # example_advanced_audio_editing()
