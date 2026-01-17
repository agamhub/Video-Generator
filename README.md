# Video Generator dengan AI & Music Replacement 🎥🎵

Aplikasi untuk membuat video shorts (Instagram Reels, TikTok, YouTube Shorts) dengan AI editing dan **kemampuan mengganti background musik** seperti di Instagram, TikTok, dan platform social media lainnya.

## 📋 Fitur Utama

### 1. **AI Video Analysis & Editing**
- Menggunakan Google Gemini untuk analisis video otomatis
- Automatic clip selection dan sequencing
- Text overlay motivasi yang di-generate oleh AI

### 2. **🎵 Advanced Audio/Music Processing**
- ✅ **Ganti musik background** (hapus audio original, ganti dengan musik baru)
- ✅ **Blend audio** (campur suara original dengan musik background)
- ✅ **Music looping** (otomatis loop musik jika lebih pendek dari video)
- ✅ **Fade in/out effects** untuk smooth audio transitions
- ✅ **Volume control** untuk musik dan suara
- ✅ **Preset configurations** untuk Instagram, TikTok, YouTube Shorts

### 3. **Video Processing**
- Crop ke format 9:16 (vertical)
- Resize ke Full HD (1920px)
- Text overlay dengan shadow effect
- Multiple clip concatenation

### 4. **Music Library Management**
- Kelola multiple musik files
- Scan folder musik otomatis
- Daftar musik yang tersedia

---

## 🚀 Quick Start

### 1. **Setup**

```bash
# Install dependencies
pip install moviepy google-genai python-dotenv

# Atau gunakan requirements.txt
pip install -r requirements.txt
```

### 2. **Konfigurasi**

Edit `sort_video_generator.py`:

```python
# Path video Anda
video_paths = [
    "/path/to/video1.mp4",
    "/path/to/video2.mp4",
    "/path/to/video3.mp4"
]

# Path musik background (PENTING!)
BACKGROUND_MUSIC_PATH = "/path/to/your/music.mp3"

# Font path
FONT_PATH = "/path/to/font.ttf"
```

### 3. **Jalankan**

```bash
python sort_video_generator.py
```

---

## 📝 Penggunaan Fitur Musik

### **Metode 1: Ganti Musik Sepenuhnya (Replace)**

Menghapus audio original dan menggantinya dengan musik baru:

```python
from audio_processor import AudioProcessor

processor = AudioProcessor()
video = VideoFileClip("video.mp4")

new_video = processor.replace_background_music(
    video_clip=video,
    music_path="music.mp3",
    volume=0.7,           # Volume 70%
    fade_in=0.5,          # Fade in 0.5 detik
    fade_out=1.0          # Fade out 1 detik
)

new_video.write_videofile("output.mp4")
```

**Kapan digunakan:**
- Video tanpa narasi/dialog
- Ingin musik yang dominan (seperti TikTok)
- Background musik hanya

---

### **Metode 2: Campur Suara + Musik (Blend)**

Menjaga audio original tapi menambah musik background:

```python
blended = processor.blend_audio(
    video_clip=video,
    music_path="music.mp3",
    voice_volume=0.4,     # Suara 40%
    music_volume=0.6      # Musik 60%
)

blended.write_videofile("output.mp4")
```

**Kapan digunakan:**
- Video dengan narasi/voiceover
- Ingin menambah musik tanpa menghilangkan suara asli
- Tutorial atau penjelasan dengan background musik

---

### **Metode 3: Gunakan Platform Presets**

Preset konfigurasi siap pakai untuk berbagai platform:

```python
from audio_processor import get_preset_config

# Untuk Instagram Reels
config = get_preset_config('instagram')
# Result: volume=0.7, voice_volume=0.3, musik dominan

# Untuk TikTok
config = get_preset_config('tiktok')
# Result: volume=0.75, voice_volume=0.25, musik sangat kuat

# Untuk YouTube Shorts
config = get_preset_config('youtube_short')
# Result: volume=0.6, voice_volume=0.4, balanced
```

**Available Presets:**
| Platform | Musik | Suara | Deskripsi |
|----------|-------|-------|-----------|
| `instagram` | 0.7 | 0.3 | Musik dominan untuk Instagram Reels |
| `tiktok` | 0.75 | 0.25 | Musik kuat TikTok style |
| `youtube_short` | 0.6 | 0.4 | Balance untuk YouTube Shorts |
| `full_voice` | 0.3 | 0.8 | Suara dominan, musik latar |
| `silent` | 0 | 0 | Hapus semua audio |

---

### **Metode 4: Music Library Management**

Kelola multiple musik files:

```python
from audio_processor import MusicLibrary

# Setup library
library = MusicLibrary("/path/to/music/folder/")

# Lihat musik yang tersedia
library.list_available_music()

# Gunakan musik dari library
music_path = library.get_music_path("epic_music.mp3")
new_video = processor.replace_background_music(video, music_path)
```

---

## 📁 File Structure

```
Video Generator/
├── sort_video_generator.py      # Main script dengan AI integration
├── audio_processor.py            # Audio/Musik processing module
├── data_processing.py            # Helper untuk data processing
├── examples_usage.py             # Contoh penggunaan lengkap
├── requirements.txt              # Dependencies
└── .env                         # Environment variables (API key)
```

---

## ⚙️ Konfigurasi Detail

### **Volume & Audio Balance**

```python
# Untuk ganti musik (replace)
replace_background_music(
    video,
    music_path="music.mp3",
    volume=0.7              # 0.0 (silent) hingga 1.0 (full volume)
)

# Untuk blend audio
blend_audio(
    video,
    music_path="music.mp3",
    voice_volume=0.4,       # Volume suara original
    music_volume=0.6        # Volume musik baru
)
```

### **Fade Effects**

```python
replace_background_music(
    video,
    music_path="music.mp3",
    fade_in=0.5,            # Fade in 0.5 detik (smooth masuk)
    fade_out=1.0            # Fade out 1 detik (smooth keluar)
)
```

**Tips:**
- `fade_in`: 0.3-1.0 detik (cocok untuk start)
- `fade_out`: 1.0-2.0 detik (cocok untuk end)
- Set `0` untuk no fade effect

---

## 🎯 Workflow Lengkap Contoh

```python
from sort_video_generator import *
from audio_processor import AudioProcessor, get_preset_config

# 1. Setup musik
music_path = "/mnt/e/2026/Music/epic_background.mp3"

# 2. Upload videos ke Gemini
uploaded_files = upload_videos(video_paths)

# 3. AI analyze
edit_plan = get_editing_instructions(uploaded_files, "Buat video motivasi")

# 4. Edit dengan musik untuk TikTok
final_video = edit_video(
    edit_plan,
    video_paths,
    music_path=music_path,
    music_volume=0.75  # Preset TikTok
)

# 5. Simpan hasil
final_video.write_videofile(
    "/output/final_video.mp4",
    fps=60,
    codec="libx264"
)
```

---

## 🔧 API Reference

### **AudioProcessor Class**

#### `replace_background_music()`
Mengganti audio video dengan musik baru.

```python
def replace_background_music(
    video_clip,           # VideoFileClip object
    music_path,           # Path ke file musik
    volume=0.7,          # Volume (0.0-1.0)
    fade_in=0.5,         # Fade in duration (detik)
    fade_out=1.0         # Fade out duration (detik)
) -> VideoFileClip
```

#### `blend_audio()`
Mencampur suara original dengan musik background.

```python
def blend_audio(
    video_clip,           # VideoFileClip dengan audio original
    music_path,           # Path ke file musik
    voice_volume=0.3,    # Volume suara original
    music_volume=0.7     # Volume musik background
) -> VideoFileClip
```

#### `remove_audio()`
Menghapus semua audio dari video.

```python
def remove_audio(video_clip) -> VideoFileClip
```

#### `adjust_volume()`
Mengatur volume audio.

```python
def adjust_volume(video_clip, volume=0.7) -> VideoFileClip
```

### **MusicLibrary Class**

#### `__init__(music_folder_path)`
Inisialisasi library musik dari folder.

#### `list_available_music()`
Tampilkan daftar musik yang tersedia.

#### `get_music_path(music_name)`
Dapatkan path musik berdasarkan nama file.

---

## 📊 Supported Audio Formats

- MP3 (.mp3)
- WAV (.wav)
- M4A (.m4a)
- AAC (.aac)
- OGG (.ogg)

---

## 🐛 Troubleshooting

### ⚠️ "File musik tidak ditemukan"
```python
# ❌ Salah
BACKGROUND_MUSIC_PATH = "music.mp3"  # Path relatif

# ✅ Benar
BACKGROUND_MUSIC_PATH = "/mnt/e/2026/Music/music.mp3"  # Path absolut
```

### ⚠️ "Video tidak memiliki audio untuk blending"
```python
# Jika video tidak punya audio, gunakan replace_background_music
# atau tambah audio terlebih dahulu
processor.replace_background_music(video, "music.mp3")
```

### ⚠️ "Musik tidak sinkron dengan video"
- **Penyebab:** Musik di-loop otomatis jika lebih pendek
- **Solusi:** Gunakan musik dengan durasi 30-45 detik untuk best looping

### ⚠️ "Proses rendering terlalu lama"
- **Solusi:**
  - Reduce FPS: `fps=30` instead of `fps=60`
  - Compress video quality
  - Use H.265 codec (lebih cepat)
  - Batch processing

---

## 💡 Best Practices

1. **Musik Selection**
   - Pilih musik dengan durasi 30-60 detik
   - Pastikan musik loopable dan smooth saat loop
   - Musik tanpa vocal lebih cocok untuk blend

2. **Volume Balance**
   - Test di berbagai platform (Instagram, TikTok, YouTube)
   - Untuk TikTok: musik lebih keras (0.75+)
   - Untuk narasi: suara lebih dominant (0.6+)

3. **Fade Settings**
   - Always gunakan fade untuk smooth audio transition
   - fade_in minimal 0.3 detik
   - fade_out minimal 0.5 detik

4. **Performance**
   - Proses per-clip lebih cepat dari proses full video
   - Gunakan lower resolution untuk preview
   - Upload 1080p versi final

---

## 📦 Requirements

```
moviepy>=1.0.0
google-genai>=2.0.0
python-dotenv>=1.0.0
```

Atau install dari `requirements.txt`:
```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create `.env` file:
```
GEMINI_API_KEY=your_api_key_here
```

---

## 📄 License

MIT License - Feel free to use and modify!

---

## 🤝 Contributing

Saran dan feedback welcome! Bisa nambah:
- More audio effects (equalization, compression)
- More platform presets
- Subtitle automation
- Real-time audio visualization

---

## 📞 Support

Butuh bantuan? Cek:
1. `examples_usage.py` untuk contoh lengkap
2. Troubleshooting section di atas
3. Documentasi di `audio_processor.py`

---

**Last Updated:** January 17, 2026
**Version:** 2.0 (dengan Music Replacement feature)
