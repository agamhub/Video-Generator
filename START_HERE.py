"""
╔════════════════════════════════════════════════════════════════════════════╗
║                         QUICK START GUIDE (3 LANGKAH)                     ║
║                    Mulai menggunakan musik dalam 5 menit!                 ║
╚════════════════════════════════════════════════════════════════════════════╝
"""

# ═════════════════════════════════════════════════════════════════════════════
# LANGKAH 1: SIAPKAN MUSIK
# ═════════════════════════════════════════════════════════════════════════════

"""
1. Siapkan file musik (.mp3 atau .wav)
   - Sumber: Pixabay, YouTube Audio Library, Unsplash Music, dll
   - Format: MP3 recommended (ukuran kecil)
   - Duration: 30-60 detik (untuk smooth looping)
   - Tempat: Buat folder bernama "Music" di project Anda

   Struktur folder:
   ├── Video Generator/
   │   ├── sort_video_generator.py
   │   ├── audio_processor.py
   │   ├── Music/
   │   │   ├── epic_background.mp3  ← File musik
   │   │   └── chill_vibes.mp3
   │   └── ...

2. Catat path lengkap musik:
   Windows (WSL):   /mnt/e/2026/Music/epic_background.mp3
   Linux:           /home/user/Music/epic_background.mp3
   macOS:           /Users/user/Music/epic_background.mp3
"""


# ═════════════════════════════════════════════════════════════════════════════
# LANGKAH 2: UPDATE KONFIGURASI
# ═════════════════════════════════════════════════════════════════════════════

"""
Buka file: sort_video_generator.py

Cari baris ini (sekitar line 27):
┌─────────────────────────────────────────────────────────────────────────┐
│ # Path Musik Background (Opsional - biarkan None jika tidak ingin ganti │
│ BACKGROUND_MUSIC_PATH = "/mnt/e/2026/Music/background_music.mp3"       │
└─────────────────────────────────────────────────────────────────────────┘

Ubah menjadi path musik Anda:
┌─────────────────────────────────────────────────────────────────────────┐
│ BACKGROUND_MUSIC_PATH = "/path/to/your/music.mp3"                      │
└─────────────────────────────────────────────────────────────────────────┘

CONTOH:
Windows/WSL:
    BACKGROUND_MUSIC_PATH = "/mnt/e/2026/Music/epic_music.mp3"

Linux:
    BACKGROUND_MUSIC_PATH = "/home/user/Music/epic_music.mp3"

macOS:
    BACKGROUND_MUSIC_PATH = "/Users/user/Music/epic_music.mp3"
"""


# ═════════════════════════════════════════════════════════════════════════════
# LANGKAH 3: JALANKAN!
# ═════════════════════════════════════════════════════════════════════════════

"""
Sekarang edit_video() akan otomatis menambahkan musik!

Di dalam sort_video_generator.py, bagian eksekusi utama:

SEBELUM (tanpa musik):
┌─────────────────────────────────────────────────────────────────────────┐
│ final_result = edit_video(edit_plan, video_paths)                       │
└─────────────────────────────────────────────────────────────────────────┘

SESUDAH (dengan musik):
┌─────────────────────────────────────────────────────────────────────────┐
│ final_result = edit_video(                                              │
│     edit_plan,                                                           │
│     video_paths,                                                         │
│     music_path=BACKGROUND_MUSIC_PATH,    ← Musik auto ditambah!        │
│     music_volume=0.7                     ← Volume (0.0-1.0)            │
│ )                                                                        │
└─────────────────────────────────────────────────────────────────────────┘

Sekarang jalankan:
    python sort_video_generator.py

✨ Video hasil akan memiliki background musik!
"""


# ═════════════════════════════════════════════════════════════════════════════
# VOLUME QUICK GUIDE
# ═════════════════════════════════════════════════════════════════════════════

"""
Atur volume sesuai platform target:

INSTAGRAM REELS:
    music_volume=0.7     # Musik dominan

TIKTOK:
    music_volume=0.75    # Musik sangat keras

YOUTUBE SHORTS:
    music_volume=0.6     # Balance musik & suara

PODCAST / NARASI:
    Gunakan blend_audio() dengan:
    voice_volume=0.6     # Suara dominan
    music_volume=0.4     # Musik latar subtle
"""


# ═════════════════════════════════════════════════════════════════════════════
# BONUS: ADVANCED USAGE (Optional)
# ═════════════════════════════════════════════════════════════════════════════

"""
Jika ingin lebih kontrol, gunakan audio_processor.py langsung:

1. GANTI MUSIK (Replace):
   ─────────────────────
   from audio_processor import AudioProcessor
   from moviepy import VideoFileClip
   
   processor = AudioProcessor()
   video = VideoFileClip("video.mp4")
   
   result = processor.replace_background_music(
       video,
       "music.mp3",
       volume=0.7,      # Volume
       fade_in=0.5,     # Smooth start (0.5 detik)
       fade_out=1.0     # Smooth end (1 detik)
   )
   
   result.write_videofile("output.mp4")


2. CAMPUR SUARA + MUSIK (Blend):
   ────────────────────────────
   result = processor.blend_audio(
       video,
       "music.mp3",
       voice_volume=0.5,    # Suara 50%
       music_volume=0.5     # Musik 50%
   )
   
   result.write_videofile("output.mp4")


3. GUNAKAN MUSIC LIBRARY:
   ──────────────────────
   from audio_processor import MusicLibrary
   
   library = MusicLibrary("/path/to/music/folder/")
   library.list_available_music()  # Lihat musik yang ada
   
   music = library.get_music_path("epic_music.mp3")
   result = processor.replace_background_music(video, music)


4. PLATFORM PRESETS:
   ────────────────
   from audio_processor import get_preset_config
   
   config = get_preset_config('instagram')  # atau 'tiktok', 'youtube_short'
   
   result = processor.replace_background_music(
       video, music,
       volume=config['music_volume'],
       fade_in=config['fade_in'],
       fade_out=config['fade_out']
   )
"""


# ═════════════════════════════════════════════════════════════════════════════
# TROUBLESHOOTING
# ═════════════════════════════════════════════════════════════════════════════

"""
❌ Error: "File musik tidak ditemukan"
   ✅ Solusi:
   - Pastikan path musik absolut (bukan relatif)
   - Cek file benar-benar ada
   - Gunakan forward slash (/) bukan backslash (\)

❌ Error: "Module tidak ditemukan"
   ✅ Solusi:
   - Pastikan audio_processor.py ada di folder yang sama
   - Install dependencies: pip install -r requirements.txt

❌ Musik tidak terdengar
   ✅ Solusi:
   - Cek volume setting (0.7 recommended)
   - Cek format musik (mp3/wav)
   - Cek file musik tidak corrupt

❌ Proses terlalu lama
   ✅ Solusi:
   - Gunakan fps=30 (lebih cepat dari 60)
   - Gunakan lebih kecil resolution
   - Split video into smaller parts

❌ Musik terputus saat loop
   ✅ Solusi:
   - Normal behavior (musik di-loop otomatis)
   - Gunakan musik dengan smooth intro/outro
   - Durasi musik 30-60 detik terbaik
"""


# ═════════════════════════════════════════════════════════════════════════════
# TIPS & TRICKS
# ═════════════════════════════════════════════════════════════════════════════

"""
💡 TIP 1: Musik Royalty-Free
   ├─ Pixabay Music: https://pixabay.com/music/
   ├─ Unsplash: https://unsplash.com/napi/search/photos
   ├─ YouTube Audio Library: https://www.youtube.com/...
   └─ Free Music Archive: https://freemusicarchive.org/

💡 TIP 2: Testing Volume
   ├─ Test di speaker berbeda
   ├─ Test di headphone juga
   ├─ Instagram/TikTok: Musik harus keras (0.7+)
   └─ Podcast: Musik subtle (0.3-0.4)

💡 TIP 3: Musik Duration
   ├─ Ideal: 30-60 detik
   ├─ Kenapa: Smooth looping
   ├─ Jika pendek: Akan di-loop otomatis
   └─ Jika panjang: Akan di-cut sesuai video duration

💡 TIP 4: Format File
   ├─ MP3 recommended (kecil & universal)
   ├─ WAV lossless (berkualitas tinggi)
   ├─ M4A/AAC (Apple format)
   └─ OGG (open format)

💡 TIP 5: Batch Processing
   Jika banyak video, gunakan loop:
   
   import os
   
   for video_file in os.listdir("videos/"):
       if video_file.endswith(".mp4"):
           video = VideoFileClip(f"videos/{video_file}")
           result = processor.replace_background_music(
               video, "music.mp3", volume=0.7
           )
           result.write_videofile(f"output/{video_file}")
"""


# ═════════════════════════════════════════════════════════════════════════════
# NEXT STEPS
# ═════════════════════════════════════════════════════════════════════════════

"""
📚 Setelah Quick Start, baca:

1. README.md
   ├─ Complete documentation
   ├─ API reference lengkap
   └─ Best practices

2. CHEAT_SHEET.py
   ├─ Visual reference
   ├─ Quick snippets
   └─ Common tasks

3. examples_usage.py
   ├─ 6+ contoh berbeda
   ├─ Advanced techniques
   └─ Integration patterns

4. INTEGRATION_GUIDE.md
   ├─ Integrasi ke Flask/Django
   ├─ Desktop app integration
   ├─ CLI tool
   └─ Custom workflows

5. QUICK_REFERENCE.py
   ├─ Production checklist
   ├─ Troubleshooting
   └─ Advanced tips
"""


# ═════════════════════════════════════════════════════════════════════════════
# QUICK REFERENCE COMMANDS
# ═════════════════════════════════════════════════════════════════════════════

"""
Copilot & jalankan:

1. SIMPLE REPLACE (Ganti musik):
   ──────────────────────────────
   from audio_processor import AudioProcessor
   from moviepy import VideoFileClip
   
   processor = AudioProcessor()
   video = VideoFileClip("video.mp4")
   result = processor.replace_background_music(video, "music.mp3", 0.7)
   result.write_videofile("output.mp4")


2. FOR INSTAGRAM:
   ───────────────
   result = processor.replace_background_music(
       video, "music.mp3",
       volume=0.7, fade_in=0.3, fade_out=1.0
   )


3. FOR TIKTOK:
   ────────────
   result = processor.replace_background_music(
       video, "music.mp3",
       volume=0.75, fade_in=0.2, fade_out=0.8
   )


4. FOR YOUTUBE SHORTS:
   ────────────────────
   result = processor.replace_background_music(
       video, "music.mp3",
       volume=0.6, fade_in=0.5, fade_out=1.5
   )


5. WITH NARASI:
   ─────────────
   result = processor.blend_audio(
       video, "music.mp3",
       voice_volume=0.5, music_volume=0.4
   )
"""


# ═════════════════════════════════════════════════════════════════════════════
# VIDEO WALKTHROUGH
# ═════════════════════════════════════════════════════════════════════════════

"""
Untuk lebih detail, ikuti workflow ini:

1. Buka sort_video_generator.py
2. Cari BACKGROUND_MUSIC_PATH (line ~27)
3. Update path ke musik Anda
4. Jalankan: python sort_video_generator.py
5. Check output video
6. Adjust volume jika perlu
7. Save ke platform target

Done! 🎉
"""


if __name__ == "__main__":
    print("""
╔════════════════════════════════════════════════════════════════════════════╗
║                  QUICK START GUIDE - SIAP DIGUNAKAN!                      ║
╚════════════════════════════════════════════════════════════════════════════╝

✅ LANGKAH 1: Siapkan file musik (mp3)
✅ LANGKAH 2: Update BACKGROUND_MUSIC_PATH di sort_video_generator.py
✅ LANGKAH 3: Jalankan python sort_video_generator.py

Video hasil akan memiliki background musik otomatis!

Untuk kontrol lebih lanjut, lihat:
- CHEAT_SHEET.py (visual reference)
- examples_usage.py (contoh lengkap)
- README.md (dokumentasi lengkap)

═════════════════════════════════════════════════════════════════════════════

Pertanyaan?
├─ Baca: CHEAT_SHEET.py untuk quick answer
├─ Cek: INTEGRATION_GUIDE.md untuk use cases lain
└─ Test: examples_usage.py untuk contoh kode

═════════════════════════════════════════════════════════════════════════════
    """)
