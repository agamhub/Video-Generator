"""
QUICK REFERENCE - Cheat Sheet untuk Audio/Musik Processing
Singkat, cepat, dan mudah digunakan!
"""

from audio_processor import AudioProcessor, MusicLibrary, get_preset_config
from moviepy import VideoFileClip

# ============================================================
# 🎵 AUDIO PROCESSOR - QUICK REFERENCE
# ============================================================

processor = AudioProcessor()

# 1️⃣ GANTI MUSIK (Replace)
# Menghapus audio original, ganti dengan musik baru
video = VideoFileClip("video.mp4")
result = processor.replace_background_music(
    video, 
    "music.mp3", 
    volume=0.7,      # 70% volume
    fade_in=0.5,     # 0.5 detik fade in
    fade_out=1.0     # 1 detik fade out
)

# 2️⃣ CAMPUR AUDIO (Blend)
# Tetap suara asli, tambah musik background
result = processor.blend_audio(
    video,
    "music.mp3",
    voice_volume=0.4,    # Suara 40%
    music_volume=0.6     # Musik 60%
)

# 3️⃣ HAPUS AUDIO (Remove)
# Menghilangkan semua suara
result = processor.remove_audio(video)

# 4️⃣ UBAH VOLUME (Adjust)
# Mengatur volume audio yang sudah ada
result = processor.adjust_volume(video, volume=0.8)


# ============================================================
# 🎬 PLATFORM PRESETS
# ============================================================

# Instagram Reels - Musik dominan, suara kecil
config = get_preset_config('instagram')
# volume=0.7, voice_volume=0.3

# TikTok - Musik sangat kuat
config = get_preset_config('tiktok')
# volume=0.75, voice_volume=0.25

# YouTube Shorts - Balance
config = get_preset_config('youtube_short')
# volume=0.6, voice_volume=0.4

# Podcast/Narasi - Suara dominan
config = get_preset_config('full_voice')
# voice_volume=0.8, music_volume=0.3

# Silent - Hapus semua audio
config = get_preset_config('silent')
# Tidak ada audio


# ============================================================
# 📚 MUSIC LIBRARY - Kelola banyak musik
# ============================================================

library = MusicLibrary("/path/to/music/folder/")

# Lihat musik yang ada
library.list_available_music()

# Ambil path musik dari library
music = library.get_music_path("awesome_music.mp3")
result = processor.replace_background_music(video, music, volume=0.7)


# ============================================================
# ⚡ QUICK ONE-LINERS
# ============================================================

# Replace musik dengan volume standard
video.write_videofile("out.mp4") if (
    lambda: processor.replace_background_music(
        VideoFileClip("in.mp4"), "music.mp3", 0.7
    )
)()

# Quick Instagram Reels
processor.replace_background_music(
    VideoFileClip("video.mp4"), 
    "music.mp3", 
    volume=0.7, 
    fade_in=0.3, 
    fade_out=1.0
).write_videofile("instagram_reel.mp4")

# Quick TikTok
processor.replace_background_music(
    VideoFileClip("video.mp4"), 
    "music.mp3", 
    volume=0.75, 
    fade_in=0.2, 
    fade_out=0.8
).write_videofile("tiktok_video.mp4")

# Quick YouTube Shorts
processor.replace_background_music(
    VideoFileClip("video.mp4"), 
    "music.mp3", 
    volume=0.6
).write_videofile("youtube_shorts.mp4")


# ============================================================
# 🎯 VOLUME LEVEL GUIDELINES
# ============================================================

VOLUME_GUIDE = {
    'silent': 0.0,                    # Mute
    'very_quiet': 0.1,              # Hampir tidak terdengar
    'quiet': 0.3,                   # Suara latar
    'normal': 0.5,                  # Balance
    'loud': 0.7,                    # Musik dominan
    'very_loud': 0.85,              # Sangat keras
    'max': 1.0                      # Full volume
}

# Contoh blend dengan volume guide
blend = processor.blend_audio(
    video,
    "music.mp3",
    voice_volume=VOLUME_GUIDE['normal'],      # 0.5
    music_volume=VOLUME_GUIDE['loud']         # 0.7
)


# ============================================================
# 🎨 FADE EFFECTS GUIDELINES
# ============================================================

# Minimal fade (cepat, sudden)
quick_fade = processor.replace_background_music(
    video, "music.mp3",
    fade_in=0.2,
    fade_out=0.5
)

# Standard fade (smooth, normal)
standard_fade = processor.replace_background_music(
    video, "music.mp3",
    fade_in=0.5,
    fade_out=1.0
)

# Smooth fade (perlahan, cinematic)
smooth_fade = processor.replace_background_music(
    video, "music.mp3",
    fade_in=1.0,
    fade_out=2.0
)

# No fade (instant, sharp)
no_fade = processor.replace_background_music(
    video, "music.mp3",
    fade_in=0,
    fade_out=0
)


# ============================================================
# 📊 QUICK COMPARISON TABLE
# ============================================================

COMPARISON = """
METHOD          | USE CASE                  | KEEP ORIGINAL | COMPLEXITY
                |                           | AUDIO         |
────────────────┼───────────────────────────┼───────────────┼──────────
Replace Audio   | Video tanpa dialog        | ❌ No         | ⭐
                | Ingin musik 100%          |               |
────────────────┼───────────────────────────┼───────────────┼──────────
Blend Audio     | Video dengan narasi       | ✅ Yes        | ⭐⭐
                | Tambah musik ke suara     |               |
────────────────┼───────────────────────────┼───────────────┼──────────
Remove Audio    | Hanya ingin visual        | ❌ No         | ⭐
                | Tanpa suara sama sekali   |               |
────────────────┼───────────────────────────┼───────────────┼──────────
Adjust Volume   | Ubah volume existing      | ✅ Yes        | ⭐
                | Audio sudah ada           |               |
"""

print(COMPARISON)


# ============================================================
# 🚨 COMMON MISTAKES & FIXES
# ============================================================

MISTAKES = {
    '❌ Musik tidak ditemukan': {
        'cause': 'Path musik salah atau tidak absolut',
        'fix': 'Gunakan path absolut: /mnt/e/2026/Music/music.mp3'
    },
    '❌ Blend tidak bekerja': {
        'cause': 'Video tidak punya audio original',
        'fix': 'Gunakan replace_background_music() atau berikan audio ke video'
    },
    '❌ Musik terputus': {
        'cause': 'Musik lebih pendek dari video',
        'fix': 'Musik akan di-loop otomatis, pastikan smooth'
    },
    '❌ Audio terlalu keras/rendah': {
        'cause': 'Volume tidak tepat',
        'fix': 'Adjust volume antara 0.3-0.8 untuk hasil terbaik'
    },
    '❌ Fade tidak smooth': {
        'cause': 'Fade duration terlalu pendek',
        'fix': 'Gunakan fade_in minimal 0.3, fade_out minimal 0.5'
    }
}

for issue, details in MISTAKES.items():
    print(f"{issue}\n  Penyebab: {details['cause']}\n  Solusi: {details['fix']}\n")


# ============================================================
# ⚙️ ADVANCED TIPS
# ============================================================

"""
1. LOOPING MUSIK
   - Jika musik < video duration, otomatis di-loop
   - Musik terbaik untuk loop: 30-45 detik
   - Pastikan intro/outro smooth untuk seamless looping

2. AUDIO QUALITY
   - MP3 128kbps = cukup untuk social media
   - MP3 192kbps = recommended balance
   - WAV = lossless tapi file besar

3. RENDERING OPTIMIZATION
   - Reduce fps untuk preview: fps=30
   - Use H.264 codec untuk smaller file: codec="libx264"
   - Batch processing untuk multiple videos

4. PLATFORM-SPECIFIC
   - Instagram: Musik 0.7, durasi 15-60 detik
   - TikTok: Musik 0.75+, trending sound penting
   - YouTube: Musik 0.6, copyright-free recommended
   - Pinterest: Minimal audio, visual penting
"""


# ============================================================
# 🎬 PRODUCTION WORKFLOW
# ============================================================

def production_workflow():
    """Workflow production-ready untuk video generation"""
    
    # 1. Setup
    processor = AudioProcessor()
    library = MusicLibrary("/music/library/")
    
    # 2. Load video
    video = VideoFileClip("raw_video.mp4")
    
    # 3. Pilih musik berdasarkan platform
    platform = 'instagram'  # atau 'tiktok', 'youtube_short'
    music = library.get_music_path("epic_background.mp3")
    
    # 4. Edit dengan preset
    if platform == 'instagram':
        result = processor.replace_background_music(
            video, music, volume=0.7, fade_in=0.3, fade_out=1.0
        )
    elif platform == 'tiktok':
        result = processor.replace_background_music(
            video, music, volume=0.75, fade_in=0.2, fade_out=0.8
        )
    else:  # youtube_short
        result = processor.replace_background_music(
            video, music, volume=0.6, fade_in=0.5, fade_out=1.5
        )
    
    # 5. Export
    output = f"output_{platform}.mp4"
    result.write_videofile(output, fps=60, codec="libx264")
    
    print(f"✓ Video untuk {platform} selesai: {output}")

# production_workflow()


if __name__ == "__main__":
    print("=" * 60)
    print("QUICK REFERENCE CARD - Audio/Musik Processing")
    print("=" * 60)
    print("\nLihat kode di atas untuk berbagai contoh penggunaan!")
    print("\nKey functions:")
    print("  - replace_background_music()")
    print("  - blend_audio()")
    print("  - remove_audio()")
    print("  - adjust_volume()")
    print("\nKey helpers:")
    print("  - get_preset_config()")
    print("  - MusicLibrary()")
