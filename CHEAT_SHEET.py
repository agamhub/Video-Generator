"""
╔════════════════════════════════════════════════════════════════════════════╗
║                   AUDIO PROCESSOR - VISUAL CHEAT SHEET                    ║
║                  Reference cepat untuk audio/musik processing              ║
╚════════════════════════════════════════════════════════════════════════════╝
"""

# ┌─────────────────────────────────────────────────────────────────────────┐
# │ 1. IMPORT & SETUP                                                       │
# └─────────────────────────────────────────────────────────────────────────┘

from audio_processor import AudioProcessor, MusicLibrary, get_preset_config
from moviepy import VideoFileClip

processor = AudioProcessor()


# ┌─────────────────────────────────────────────────────────────────────────┐
# │ 2. GANTI MUSIK (Replace Audio)                                         │
# └─────────────────────────────────────────────────────────────────────────┘

"""
┌─ GANTI MUSIK ─────────────────────────────────────────────────────────┐
│                                                                       │
│ Fungsi: Hapus audio original, ganti dengan musik baru               │
│                                                                       │
│ Usage:                                                               │
│   processor.replace_background_music(                               │
│       video_clip,           ← Video object (VideoFileClip)          │
│       "music.mp3",          ← Path ke file musik                    │
│       volume=0.7,           ← Volume (0.0-1.0)                      │
│       fade_in=0.5,          ← Fade in duration (detik)              │
│       fade_out=1.0          ← Fade out duration (detik)             │
│   )                                                                  │
│                                                                       │
│ Contoh Cepat:                                                       │
│   video = VideoFileClip("input.mp4")                                │
│   result = processor.replace_background_music(                      │
│       video, "music.mp3", volume=0.7                                │
│   )                                                                  │
│   result.write_videofile("output.mp4")                              │
│                                                                       │
│ Volume Recommendation:                                               │
│   Instagram: 0.7                                                     │
│   TikTok:    0.75-0.85                                              │
│   YouTube:   0.6                                                     │
│   Podcast:   N/A (gunakan blend_audio)                              │
│                                                                       │
│ Fade Recommendation:                                                 │
│   Quick:     fade_in=0.2, fade_out=0.5                              │
│   Standard:  fade_in=0.5, fade_out=1.0                              │
│   Smooth:    fade_in=1.0, fade_out=2.0                              │
│                                                                       │
└───────────────────────────────────────────────────────────────────────┘
"""

# Contoh Praktis:
video = VideoFileClip("video.mp4")
result = processor.replace_background_music(
    video,
    "/path/to/music.mp3",
    volume=0.7,
    fade_in=0.5,
    fade_out=1.0
)


# ┌─────────────────────────────────────────────────────────────────────────┐
# │ 3. CAMPUR AUDIO (Blend Audio)                                          │
# └─────────────────────────────────────────────────────────────────────────┘

"""
┌─ CAMPUR AUDIO (BLEND) ─────────────────────────────────────────────┐
│                                                                     │
│ Fungsi: Mix suara original + musik background                     │
│                                                                     │
│ Usage:                                                             │
│   processor.blend_audio(                                           │
│       video_clip,           ← Video dengan audio original         │
│       "music.mp3",          ← Background musik                    │
│       voice_volume=0.4,     ← Volume suara (0.0-1.0)              │
│       music_volume=0.6      ← Volume musik (0.0-1.0)              │
│   )                                                                │
│                                                                     │
│ Contoh Cepat:                                                     │
│   result = processor.blend_audio(                                 │
│       video,                                                       │
│       "music.mp3",                                                 │
│       voice_volume=0.4,      # Suara 40%                          │
│       music_volume=0.6       # Musik 60%                          │
│   )                                                                │
│                                                                     │
│ Balance Recommendation:                                            │
│   Musik Dominan:  voice=0.3, music=0.7                            │
│   Balance:        voice=0.4, music=0.6                            │
│   Suara Dominan:  voice=0.6, music=0.4                            │
│   Narasi Focus:   voice=0.8, music=0.2                            │
│                                                                     │
│ Catatan:                                                           │
│   ✓ Video HARUS punya audio original                              │
│   ✓ Musik akan di-loop jika lebih pendek                          │
│   ✓ Durasi tergantung video, bukan musik                          │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
"""

# Contoh Praktis:
result = processor.blend_audio(
    video,
    "/path/to/music.mp3",
    voice_volume=0.5,   # Dengar suara jelas
    music_volume=0.4    # Musik latar subtle
)


# ┌─────────────────────────────────────────────────────────────────────────┐
# │ 4. KONTROL VOLUME                                                       │
# └─────────────────────────────────────────────────────────────────────────┘

"""
┌─ KONTROL VOLUME ──────────────────────────────────────────────────┐
│                                                                   │
│ Fungsi: Ubah volume audio yang sudah ada di video               │
│                                                                   │
│ Usage:                                                           │
│   processor.adjust_volume(                                       │
│       video_clip,           ← Video dengan audio                │
│       volume=0.7            ← Volume baru (0.0-1.0)             │
│   )                                                              │
│                                                                   │
│ Contoh:                                                          │
│   result = processor.adjust_volume(video, volume=0.8)            │
│                                                                   │
│ Volume Levels:                                                   │
│   0.0  = Mute / Silent                                           │
│   0.3  = Very Quiet (latar belakang)                             │
│   0.5  = Normal / Balance                                        │
│   0.7  = Loud (dominan)                                          │
│   0.85 = Very Loud                                               │
│   1.0  = Maximum / Full Volume                                   │
│                                                                   │
│ Kapan Digunakan:                                                 │
│   ✓ Setelah add/blend music                                      │
│   ✓ Untuk fine-tuning volume                                     │
│   ✓ Testing platform-specific volume                             │
│                                                                   │
└─────────────────────────────────────────────────────────────────┘
"""

result = processor.adjust_volume(video, volume=0.8)


# ┌─────────────────────────────────────────────────────────────────────────┐
# │ 5. HAPUS AUDIO                                                          │
# └─────────────────────────────────────────────────────────────────────────┘

"""
┌─ HAPUS AUDIO (REMOVE) ────────────────────────────────────────────┐
│                                                                   │
│ Fungsi: Menghapus SEMUA audio dari video                         │
│                                                                   │
│ Usage:                                                           │
│   processor.remove_audio(video_clip)                             │
│                                                                   │
│ Contoh:                                                          │
│   silent_video = processor.remove_audio(video)                   │
│   silent_video.write_videofile("output.mp4")                     │
│                                                                   │
│ Kapan Digunakan:                                                 │
│   ✓ Ingin video tanpa suara                                      │
│   ✓ Planning to add custom audio nanti                           │
│   ✓ Remove unwanted background noise                             │
│                                                                   │
└─────────────────────────────────────────────────────────────────┘
"""

silent_video = processor.remove_audio(video)


# ┌─────────────────────────────────────────────────────────────────────────┐
# │ 6. PLATFORM PRESETS                                                     │
# └─────────────────────────────────────────────────────────────────────────┘

"""
┌─ PLATFORM PRESETS ────────────────────────────────────────────────┐
│                                                                   │
│ Fungsi: Pre-configured settings untuk berbagai platform          │
│                                                                   │
│ Usage:                                                           │
│   config = get_preset_config('platform_name')                    │
│                                                                   │
│ Available Presets:                                               │
│                                                                   │
│   'instagram'        (Instagram Reels)                            │
│   - Music:  0.7      | Voice: 0.3                                │
│   - Fade In: 0.3s    | Fade Out: 1.0s                            │
│   - Best untuk: Musik dominan, video pendek                      │
│                                                                   │
│   'tiktok'           (TikTok)                                     │
│   - Music:  0.75     | Voice: 0.25                               │
│   - Fade In: 0.2s    | Fade Out: 0.8s                            │
│   - Best untuk: Musik SANGAT kuat, trending sounds              │
│                                                                   │
│   'youtube_short'    (YouTube Shorts)                             │
│   - Music:  0.6      | Voice: 0.4                                │
│   - Fade In: 0.5s    | Fade Out: 1.5s                            │
│   - Best untuk: Balance musik & narasi                           │
│                                                                   │
│   'full_voice'       (Podcast/Narasi)                             │
│   - Music:  0.3      | Voice: 0.8                                │
│   - Fade In: 0.5s    | Fade Out: 1.0s                            │
│   - Best untuk: Fokus pada narasi, musik latar subtle            │
│                                                                   │
│   'silent'           (Silent Video)                               │
│   - Music:  0.0      | Voice: 0.0                                │
│   - Best untuk: Visual only, no audio                            │
│                                                                   │
│ Contoh Penggunaan:                                               │
│   # Untuk Instagram                                              │
│   config = get_preset_config('instagram')                        │
│   result = processor.replace_background_music(                   │
│       video, music,                                              │
│       volume=config['music_volume'],                             │
│       fade_in=config['fade_in'],                                 │
│       fade_out=config['fade_out']                                │
│   )                                                              │
│                                                                   │
│   # Shortcut untuk TikTok                                        │
│   processor.replace_background_music(video, music, 0.75)         │
│                                                                   │
└─────────────────────────────────────────────────────────────────┘
"""

# Instagram Reels
config_ig = get_preset_config('instagram')
result_ig = processor.replace_background_music(
    video, music, 
    volume=config_ig['music_volume'],
    fade_in=config_ig['fade_in'],
    fade_out=config_ig['fade_out']
)

# TikTok
config_tt = get_preset_config('tiktok')
result_tt = processor.replace_background_music(
    video, music,
    volume=config_tt['music_volume']
)

# YouTube Shorts
config_yt = get_preset_config('youtube_short')
result_yt = processor.replace_background_music(video, music, volume=0.6)


# ┌─────────────────────────────────────────────────────────────────────────┐
# │ 7. MUSIC LIBRARY                                                        │
# └─────────────────────────────────────────────────────────────────────────┘

"""
┌─ MUSIC LIBRARY ───────────────────────────────────────────────────┐
│                                                                   │
│ Fungsi: Kelola multiple musik files dalam satu folder            │
│                                                                   │
│ Setup:                                                           │
│   library = MusicLibrary("/path/to/music/folder/")               │
│                                                                   │
│ Methods:                                                         │
│   library.list_available_music()    # Lihat musik yang ada       │
│   library.get_music_path("name")    # Ambil path musik           │
│                                                                   │
│ Contoh:                                                          │
│   library = MusicLibrary("/mnt/e/2026/Music/")                   │
│                                                                   │
│   # Lihat musik yang tersedia                                    │
│   library.list_available_music()                                 │
│   # Output:                                                       │
│   # 📚 Musik yang Tersedia:                                      │
│   #   1. epic_background.mp3                                     │
│   #   2. chill_vibes.mp3                                         │
│   #   3. upbeat_energy.mp3                                       │
│                                                                   │
│   # Gunakan musik dari library                                   │
│   music = library.get_music_path("epic_background.mp3")          │
│   result = processor.replace_background_music(video, music)      │
│                                                                   │
│ Supported Formats:                                               │
│   ✓ .mp3   (recommended - kecil & universal)                     │
│   ✓ .wav   (lossless - berkualitas tinggi)                       │
│   ✓ .m4a   (Apple format)                                        │
│   ✓ .aac   (Advanced Audio)                                      │
│   ✓ .ogg   (Open format)                                         │
│                                                                   │
│ Tips:                                                            │
│   ✓ Organize music by: Genre, Mood, Duration, Platform          │
│   ✓ Use meaningful filenames: "epic_upbeat_45sec.mp3"            │
│   ✓ Ideal musik duration: 30-60 seconds (untuk looping)          │
│                                                                   │
└─────────────────────────────────────────────────────────────────┘
"""

library = MusicLibrary("/music/folder/")
library.list_available_music()
music = library.get_music_path("epic_music.mp3")
result = processor.replace_background_music(video, music, volume=0.7)


# ┌─────────────────────────────────────────────────────────────────────────┐
# │ 8. QUICK REFERENCE - COMMON TASKS                                       │
# └─────────────────────────────────────────────────────────────────────────┘

"""
╔═════════════════════════════════════════════════════════════════════════════╗
║                        QUICK REFERENCE TABLE                               ║
╠═════════════════════════════════════════════════════════════════════════════╣
║                                                                             ║
║ TASK                          FUNCTION              PARAMETERS              ║
║ ───────────────────────────────────────────────────────────────────────    ║
║ Ganti musik                   replace_background    video, music_path,     ║
║ (Hapus audio original)        _music()              volume                 ║
║                                                                             ║
║ Campur suara + musik          blend_audio()         video, music_path,     ║
║ (Tetap audio original)                              voice_vol, music_vol   ║
║                                                                             ║
║ Ubah volume audio             adjust_volume()       video, volume           ║
║                                                                             ║
║ Hapus semua audio             remove_audio()        video                   ║
║                                                                             ║
║ Gunakan preset config         get_preset_config()   platform_name          ║
║                                                                             ║
║ Kelola musik library          MusicLibrary()        folder_path             ║
║                                                                             ║
╚═════════════════════════════════════════════════════════════════════════════╝
"""


# ┌─────────────────────────────────────────────────────────────────────────┐
# │ 9. VOLUME VISUAL GUIDE                                                  │
# └─────────────────────────────────────────────────────────────────────────┘

"""
╔═════════════════════════════════════════════════════════════════════════════╗
║                        VOLUME REFERENCE CHART                              ║
╠═════════════════════════════════════════════════════════════════════════════╣
║                                                                             ║
║ VALUE    DESCRIPTION          USAGE                  PLATFORMS              ║
║ ─────────────────────────────────────────────────────────────────────────  ║
║ 0.0      SILENT              Remove all audio       Silent videos           ║
║          ▓░░░░░░░░░░░░░░░░   (mute)                                        ║
║                                                                             ║
║ 0.2      VERY QUIET          Subtle background     Podcast intro/outro     ║
║          ▓▓░░░░░░░░░░░░░░░   latar saja                                    ║
║                                                                             ║
║ 0.3      QUIET               Background music       YouTube tutorial        ║
║          ▓▓▓░░░░░░░░░░░░░░   support narasi         Podcast with BGM        ║
║                                                                             ║
║ 0.5      NORMAL              Balance music &        News, Documentary      ║
║          ▓▓▓▓▓░░░░░░░░░░░    suara                  Educational content    ║
║                                                                             ║
║ 0.6      LOUD                Musik lebih dominan    YouTube Shorts ⭐       ║
║          ▓▓▓▓▓▓░░░░░░░░░░    dari suara             Social media            ║
║                                                                             ║
║ 0.7      LOUDER              Musik dominan,         Instagram Reels ⭐      ║
║          ▓▓▓▓▓▓▓░░░░░░░░░    suara background       Music videos            ║
║                                                                             ║
║ 0.8      VERY LOUD           Musik sangat dominan   Energetic videos       ║
║          ▓▓▓▓▓▓▓▓░░░░░░░░                                                  ║
║                                                                             ║
║ 0.85     EXTREMELY LOUD      Musik 100% focus       TikTok trending         ║
║          ▓▓▓▓▓▓▓▓▓░░░░░░░                           Viral content           ║
║                                                                             ║
║ 1.0      MAXIMUM             Full volume musik      Testing/Reference       ║
║          ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓   (distorsi bisa terjadi)                         ║
║                                                                             ║
╚═════════════════════════════════════════════════════════════════════════════╝
"""


# ┌─────────────────────────────────────────────────────────────────────────┐
# │ 10. COMPLETE WORKFLOW EXAMPLE                                           │
# └─────────────────────────────────────────────────────────────────────────┘

"""
╔═════════════════════════════════════════════════════════════════════════════╗
║                    COMPLETE WORKFLOW EXAMPLE                               ║
║                   (Copy-paste ready to use!)                               ║
╚═════════════════════════════════════════════════════════════════════════════╝
"""

def complete_workflow_example():
    """Workflow lengkap: Load → Edit → Add Music → Save"""
    
    # Step 1: Setup
    processor = AudioProcessor()
    library = MusicLibrary("/path/to/music/")
    
    # Step 2: Load video
    video = VideoFileClip("input.mp4")
    
    # Step 3: Pilih platform target
    platform = 'instagram'  # atau 'tiktok', 'youtube_short'
    
    # Step 4: Pilih musik
    music = library.get_music_path("epic_music.mp3")
    
    # Step 5: Apply audio processing
    if platform == 'instagram':
        result = processor.replace_background_music(
            video, music,
            volume=0.7,
            fade_in=0.3,
            fade_out=1.0
        )
    elif platform == 'tiktok':
        result = processor.replace_background_music(
            video, music,
            volume=0.75,
            fade_in=0.2,
            fade_out=0.8
        )
    else:  # youtube_short
        result = processor.replace_background_music(
            video, music,
            volume=0.6,
            fade_in=0.5,
            fade_out=1.5
        )
    
    # Step 6: Save output
    output_name = f"output_{platform}.mp4"
    result.write_videofile(output_name, fps=30, codec="libx264")
    
    print(f"✓ Selesai! Output: {output_name}")


# ┌─────────────────────────────────────────────────────────────────────────┐
# │ 11. TROUBLESHOOTING REFERENCE                                           │
# └─────────────────────────────────────────────────────────────────────────┘

"""
╔═════════════════════════════════════════════════════════════════════════════╗
║                    TROUBLESHOOTING QUICK REFERENCE                         ║
╚═════════════════════════════════════════════════════════════════════════════╝

❌ PROBLEM                          ✅ SOLUTION
─────────────────────────────────────────────────────────────────────────────
Audio tidak berubah                 Check: volume parameter (0.0-1.0)
                                    Try: volume=0.5 untuk test

Musik tidak terdengar               Check: path musik correct
                                    Check: file format supported
                                    Try: print(os.path.exists(music_path))

Blend audio tidak bekerja           Check: video punya audio original
                                    Try: gunakan replace_background_music()

Musik terputus saat loop            Normal! Musik di-loop otomatis
                                    Solution: Use music 30-60s untuk smooth

Proses render terlalu lama          Reduce FPS: fps=30 (default 60)
                                    Use: smaller resolution untuk preview
                                    Try: split video into chunks

Audio sync tidak sempurna           Check: musik tidak corrupt
                                    Try: convert ke MP3 format
                                    Use: different audio file

Volume terlalu keras/rendah         Adjust: volume parameter
                                    Test: di speaker berbeda
                                    Platform: Instagram/TikTok = 0.7+

File musik tidak ditemukan          Use: absolute path (/mnt/...) 
                                    NOT: relative path (music.mp3)
                                    Check: file permissions
"""

print("\n✨ Cheat Sheet siap digunakan!\n")
print("Untuk detail lebih lanjut, baca: README.md")
