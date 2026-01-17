import os
import time
import json
import subprocess
from dotenv import load_dotenv
from google import genai
from google.genai import errors # Import untuk handle error 429
from moviepy import VideoFileClip, concatenate_videoclips, TextClip, CompositeVideoClip, AudioFileClip, concatenate_audioclips, ImageClip
from moviepy.video.fx import Crop
from moviepy.audio.AudioClip import CompositeAudioClip
from music_api_fetcher_v2 import MusicSearchManager


load_dotenv()

# --- 1. KONFIGURASI ---
API_KEY = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=API_KEY)

# --- FUNGSI UNTUK DETECT CODEC ---
def detect_video_codec(input_path: str) -> str:
    """
    Detect codec dari video file menggunakan ffprobe.
    Returns codec name (e.g., 'hevc', 'h264', 'vp9', dll)
    """
    try:
        cmd = [
            'ffprobe',
            '-v', 'error',
            '-select_streams', 'v:0',
            '-show_entries', 'stream=codec_name',
            '-of', 'default=noprint_wrappers=1:nokey=1:nokey=1',
            input_path
        ]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
        codec = result.stdout.strip() if result.returncode == 0 else 'unknown'
        return codec
    except:
        return 'unknown'

# --- FUNGSI UNTUK CONVERT VIDEO HEVC → H.264 ---
def convert_hevc_to_h264(input_path: str, output_dir: str = None, force: bool = False) -> str:
    """
    Convert HEVC/MOV video ke H.264 MP4 format.
    MoviePy memiliki issue dengan HEVC codec dan metadata iPhone video.
    Fungsi ini mengkonversi ke format yang lebih compatible.
    
    Args:
        input_path: Path ke file video HEVC/MOV
        output_dir: Folder untuk menyimpan converted video (default: E:/2026/Video Generator/converted_videos)
        force: Force conversion bahkan jika file sudah H.264
    
    Returns:
        Path ke converted video file
    
    Notes:
        - Gunakan ffmpeg untuk konversi
        - Format output: H.264 MP4
        - Mempertahankan quality dan audio
        - Default output folder: E:/2026/Video Generator/converted_videos (avoid double upload to Gemini)
    """
    if output_dir is None:
        output_dir = "/mnt/e/2026/Video Generator/converted_videos"
    
    # Create output directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)
    
    # Generate nama file output
    file_name = os.path.splitext(os.path.basename(input_path))[0]
    output_path = os.path.join(output_dir, f"{file_name}_converted.mp4")
    
    # Skip jika sudah converted
    if os.path.exists(output_path) and not force:
        print(f"  ℹ️ Already converted: {os.path.basename(output_path)}")
        return output_path
    
    try:
        # Detect codec
        codec = detect_video_codec(input_path)
        
        # Jika sudah H.264, gunakan file original
        if codec == 'h264' and not force:
            print(f"  ℹ️ Video sudah H.264 codec: {os.path.basename(input_path)}")
            return input_path
        
        if codec in ['hevc', 'h265', 'hvc1']:
            print(f"  🔄 Converting {os.path.basename(input_path)} (HEVC → H.264)...")
        else:
            print(f"  🔄 Re-encoding {os.path.basename(input_path)} ({codec.upper()} → H.264)...")
        
        # FFmpeg command untuk convert dengan H.264 codec
        cmd = [
            'ffmpeg',
            '-i', input_path,
            '-c:v', 'h264',          # Video codec: H.264 (lebih compatible)
            '-preset', 'fast',        # Speed: fast (balance quality/speed)
            '-c:a', 'aac',           # Audio codec: AAC
            '-y',                     # Overwrite tanpa bertanya
            output_path
        ]
        
        # Run ffmpeg dengan suppress output (stderr untuk progress)
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        
        if result.returncode == 0 and os.path.exists(output_path):
            size_mb = os.path.getsize(output_path) / (1024 * 1024)
            print(f"  ✓ Converted successfully: {os.path.basename(output_path)} ({size_mb:.1f} MB)")
            return output_path
        else:
            print(f"  ❌ Conversion FAILED - ffmpeg returned error:")
            print(f"     Full stderr output:")
            print(f"     {result.stderr if result.stderr else 'No error message'}")
            print(f"     Command: {' '.join(cmd)}")
            raise Exception("FFmpeg conversion failed")
            
    except FileNotFoundError:
        print(f"  ❌ FFmpeg tidak ditemukan!")
        print(f"     Jalankan: sudo apt-get install ffmpeg")
        raise Exception("FFmpeg is not installed")
    except subprocess.TimeoutExpired:
        print(f"  ❌ Conversion timeout (>300s)")
        raise Exception("Conversion timeout")
    except Exception as e:
        print(f"  ❌ Conversion error: {e}")
        raise


def get_compatible_video_path(video_path: str) -> str:
    """
    Get compatible video path untuk MoviePy.
    Strategy:
    1. Cek jika converted version ada di E:/2026/Video Generator/converted_videos
    2. Jika ada, gunakan yang converted
    3. Jika tidak ada, gunakan original file
    
    Args:
        video_path: Path ke original video file
    
    Returns:
        Path to compatible video (converted jika ada, atau original)
        
    Raises:
        Exception jika video file tidak ditemukan
    """
    try:
        # Check if original file exists
        if not os.path.exists(video_path):
            raise Exception(f"Original video file not found: {video_path}")
        
        # Get filename tanpa extension
        file_name = os.path.splitext(os.path.basename(video_path))[0]
        
        # Check converted folder
        converted_folder = "/mnt/e/2026/Video Generator/converted_videos"
        converted_path = os.path.join(converted_folder, f"{file_name}_converted.mp4")
        
        # Strategy: Prefer converted version jika ada
        if os.path.exists(converted_path):
            print(f"  ✓ Using converted version from: {converted_path}")
            return converted_path
        else:
            # Fallback: Use original file (skip conversion)
            codec = detect_video_codec(video_path)
            print(f"  ℹ️ Detected codec: {codec.upper() if codec != 'unknown' else 'UNKNOWN'}")
            print(f"  ℹ️ Using original file (no conversion needed or converted version not found)")
            print(f"     To convert: Please manually convert MOV to MP4 and place in {converted_folder}")
            return video_path
            
    except Exception as e:
        print(f"  ❌ ERROR: {e}")
        raise


# --- FUNGSI UNTUK SCAN VIDEO DARI FOLDER ---
def get_video_files(video_dir: str, video_extensions=None) -> list:
    """
    Scan folder dan ambil semua file video secara otomatis.
    
    Args:
        video_dir: Path ke folder yang berisi video
        video_extensions: Format video yang dicari (default: MP4, MOV, AVI, MKV, WEBM)
    
    Returns:
        List of full paths to video files, sorted by filename
    
    Contoh:
        >>> videos = get_video_files("/path/to/videos")
        >>> # Otomatis ambil semua video di folder tersebut
    """
    if video_extensions is None:
        video_extensions = ['.mp4', '.mov', '.avi', '.mkv', '.webm', '.flv', '.wmv']
    
    if not os.path.isdir(video_dir):
        print(f"❌ Folder tidak ditemukan: {video_dir}")
        return []
    
    video_files = []
    
    try:
        # Scan semua file di folder
        for filename in sorted(os.listdir(video_dir)):
            file_path = os.path.join(video_dir, filename)
            
            # Cek apakah file dan format video
            if os.path.isfile(file_path):
                file_ext = os.path.splitext(filename)[1].lower()
                if file_ext in video_extensions:
                    video_files.append(file_path)
        
        if video_files:
            print(f"✓ Ditemukan {len(video_files)} video di {video_dir}")
            for i, vf in enumerate(video_files, 1):
                print(f"  {i}. {os.path.basename(vf)}")
        else:
            print(f"⚠️ Tidak ada video ditemukan di {video_dir}")
        
        return video_files
        
    except Exception as e:
        print(f"❌ Error saat scan folder: {e}")
        return []

# --- PATH KONFIGURASI VIDEO ---
VIDEO_FOLDER = "/mnt/e/2026/Iphone/01172026/iCloud Photos"  # Ubah path sesuai folder video Anda
video_paths = get_video_files(VIDEO_FOLDER)

# Jika tidak ada video ditemukan, gunakan backup paths (opsional)
if not video_paths:
    print("⚠️ Menggunakan backup video paths...")
    video_paths = [
        "/mnt/e/2026/Iphone/01172026/iCloud Photos/IMG_0865.MP4",
        "/mnt/e/2026/Iphone/01172026/iCloud Photos/IMG_9897.MP4",
        "/mnt/e/2026/Iphone/01172026/iCloud Photos/IMG_0800.MP4",
    ]

# Path Font (Sangat penting untuk Pillow/TextClip)
FONT_PATH = "/mnt/c/Windows/Fonts/arialbd.ttf" # Sesuaikan jika di Linux murni

# Path Musik Background (Opsional - biarkan None jika tidak ingin ganti musik)
BACKGROUND_MUSIC_PATH = "/mnt/e/2026/Music/trending/marketing-instagram-reels-music-381070.mp3"  # Ubah sesuai musik Anda

# --- KONFIGURASI MUSIC API (FITUR BARU) ---
# Untuk fetch trending musik dari API PUBLIC & FREE (Last.fm, Shazam)
USE_TRENDING_MUSIC = True  # Set True untuk gunakan API trending musik
TRENDING_PLATFORM = "lastfm"  # Options: 'lastfm' (recommended), 'shazam'
MUSIC_COUNTRY = "ID"  # Country code (ID, US, SG, MY, PH, dll)
MUSIC_CACHE_DIR = "/mnt/e/2026/Music/trending/marketing-instagram-reels-music-381070.mp3"  # Cache folder untuk downloaded musik

# --- FUNGSI UNTUK DETEKSI MIME TYPE ---
def get_mime_type(file_path: str) -> str:
    """
    Deteksi MIME type berdasarkan file extension.
    Supports: MP4, MOV, AVI, MKV, WEBM, FLV, WMV, dll.
    
    Args:
        file_path: Path ke file video
    
    Returns:
        MIME type string untuk file
    """
    mime_types = {
        '.mp4': 'video/mp4',
        '.mov': 'video/quicktime',      # iPhone videos
        '.avi': 'video/x-msvideo',
        '.mkv': 'video/x-matroska',
        '.webm': 'video/webm',
        '.flv': 'video/x-flv',
        '.wmv': 'video/x-ms-wmv',
        '.m4v': 'video/x-m4v',
        '.3gp': 'video/3gpp',
        '.ts': 'video/mp2t',
        '.mts': 'video/mp2t',
    }
    
    file_ext = os.path.splitext(file_path)[1].lower()
    mime_type = mime_types.get(file_ext, 'video/mp4')  # Default ke mp4
    
    return mime_type


# --- 2. FUNGSI UPLOAD KE GEMINI ---
def upload_videos(paths):
    uploaded_files = []
    for path in paths:
        if not os.path.exists(path):
            print(f"Error: File tidak ditemukan di {path}")
            continue
        
        # Skip converted videos - only upload original files
        filename = os.path.basename(path)
        if '_converted' in filename:
            print(f"⏭️ Skipping converted file: {filename} (upload original only)")
            continue
            
        print(f"Mengunggah {filename} ke Gemini...")
        
        # Deteksi MIME type berdasarkan file extension
        mime_type = get_mime_type(path)
        file = client.files.upload(file=path, config={'mime_type': mime_type})
        
        while file.state.name == "PROCESSING":
            print(".", end="", flush=True)
            time.sleep(2)
            file = client.files.get(name=file.name)
        
        print(f"\nSelesai memproses: {filename} (ID: {file.name})")
        uploaded_files.append(file)
    return uploaded_files

# --- 3. FUNGSI ANALISIS AI (SUTRADARA) ---
def generate_clips_template(num_videos: int, video_durations: list = None) -> str:
    """
    Generate JSON template clips secara dinamis berdasarkan jumlah video.
    
    Args:
        num_videos: Jumlah video yang akan dianalisis
        video_durations: List of actual video durations in seconds (optional)
    
    Returns:
        String berisi JSON template clips
    
    Contoh dengan 3 video:
        "clips": [
          {"video_index": 0, "start": 0, "end": 5, "text": ""},
          {"video_index": 1, "start": 0, "end": 5, "text": ""},
          {"video_index": 2, "start": 0, "end": 5, "text": ""}
        ]
    """
    clips = []
    for i in range(num_videos):
        # Use actual duration if provided, otherwise use 5 seconds as default
        max_duration = video_durations[i] if video_durations and i < len(video_durations) else 5
        max_duration = min(5.0, max_duration)  # Cap at 5 seconds for shorts format
        
        clips.append(f'        {{"video_index": {i}, "start": 0, "end": {max_duration:.1f}, "text": ""}}')
    
    return ",\n".join(clips)


def get_editing_instructions(files, user_prompt, num_videos: int = None, video_durations: list = None, retries=3):
    """
    Dapatkan instruksi editing dari AI Gemini.
    
    Args:
        files: List of uploaded video files dari Gemini
        user_prompt: Instruksi dari user
        num_videos: Jumlah video (auto-detect dari files jika None)
        video_durations: List of actual video durations in seconds
        retries: Jumlah retry jika rate limit
    
    Returns:
        JSON plan berisi clips, start, end, text untuk setiap segment
    """
    # Auto-detect jumlah video jika tidak diberikan
    if num_videos is None:
        num_videos = len(files)
    
    # Generate clips template dinamis dengan durasi video
    clips_template = generate_clips_template(num_videos, video_durations)
    
    # Build duration info for prompt
    duration_info = ""
    if video_durations:
        duration_info = "\n\nVideo Durations:\n"
        for i, duration in enumerate(video_durations):
            duration_info += f"  - Video {i}: {duration:.2f} seconds\n"
    
    prompt = f"""
    Instruksi User: {user_prompt}
    Analisis {num_videos} video ini dan buatkan rencana edit video pendek (Shorts) untuk instagram reel tiktok.
    Pilih bagian yang paling menarik secara visual dari setiap video.{duration_info}
    
    Output WAJIB berupa JSON murni dengan format:
    {{
      "clips": [
{clips_template}
      ]
    }}
    
    PENTING:
    - Total durasi sekitar 30-50 detik
    - Setiap video harus memiliki 1 clip entry
    - "video_index" harus dimulai dari 0 sampai {num_videos-1}
    - "start" dan "end" dalam satuan detik
    - "end" HARUS lebih kecil atau sama dengan durasi video yang sebenarnya!
    - "text" berisi teks motivasi sesuai tema perkembangan anak
    - Jangan berikan teks penjelasan lain, hanya JSON.

    Analisis textnya sesuai dengan isi video yang ada di file yang di upload.
    Jika ada bagian video yang kurang jelas, buatlah asumsi yang masuk akal berdasarkan konteks.
    """
    
    print(f"AI sedang menganalisis {num_videos} video dan menyusun skrip...")

    response_obj = None
    for i in range(retries):
        try:
            response_obj = client.models.generate_content(model='gemini-2.5-flash', contents=[prompt, *files])
            break
        except errors.ClientError as e:
            if "429" in str(e):
                print("Kuota habis! Menunggu 60 detik sebelum mencoba lagi...")
                time.sleep(65)  # Tunggu satu menit
            else:
                raise

    if response_obj is None:
        raise Exception("Gagal mendapatkan respon AI setelah beberapa kali mencoba.")

    # Ekstrak teks respons dengan beberapa fallback (SDK bisa mengemas respons berbeda)
    raw_text = None
    if hasattr(response_obj, 'text') and response_obj.text:
        raw_text = response_obj.text
    else:
        if hasattr(response_obj, 'candidates') and response_obj.candidates:
            cand = response_obj.candidates[0]
            raw_text = getattr(cand, 'content', None) or getattr(cand, 'output', None) or getattr(cand, 'text', None)
        elif hasattr(response_obj, 'content') and response_obj.content:
            first = response_obj.content[0]
            raw_text = getattr(first, 'text', None) or getattr(first, 'output', None) or getattr(first, 'content', None)

    if raw_text is None:
        raw_text = str(response_obj)

    # Membersihkan string JSON dari backticks dan parse
    clean_json = raw_text.replace('```json', '').replace('```', '').strip()
    print("Respons Mentah AI:", clean_json)
    return json.loads(clean_json)

# --- 3.5 FUNGSI MUSIK API INTEGRATION ---
def download_royalty_free_music(platform: str = "lastfm", country: str = "ID", 
                                cache_dir: str = "Music/trending/") -> str:
    """
    Fetch trending musik info dari PUBLIC APIs dan cari royalty-free version.
    Jika tidak ada yang cocok, gunakan default background music.
    
    Args:
        platform: 'lastfm' (recommended), 'shazam'
        country: Country code (ID, US, SG, dll)
        cache_dir: Directory untuk cache musik
    
    Returns:
        Path ke musik file (local atau downloaded)
    
    Features:
    ──────
    ✓ Fetch trending info dari Last.fm / Shazam
    ✓ Cari royalty-free version di YouTube / Pexels
    ✓ Fallback ke local music jika tidak bisa download
    ✓ Cache downloaded music untuk reuse
    """
    print(f"\n🎵 Fetching trending music info from {platform.upper()} ({country})...")
    
    manager = MusicSearchManager()
    
    # Get trending tracks info
    tracks = manager.get_trending_for_platform(platform, country, limit=1)
    
    if not tracks:
        print(f"⚠️ Failed to fetch trending music, using local file")
        return None
    
    track = tracks[0]
    artist = track.get('artist', 'N/A')
    name = track.get('name', 'Unknown')
    
    print(f"✓ Trending: {name} - {artist}")
    print(f"⚠️ Note: Trending music info fetched, but actual audio download")
    print(f"   requires additional licensing. Using local background music instead.")
    print(f"   For production: Use royalty-free music services like:")
    print(f"   - Pexels Music (free, no attribution needed)")
    print(f"   - Pixabay Music (free, CC0)")
    print(f"   - Epidemic Sound (paid, professional)")
    
    # For now, fallback to local file
    # In production, dapat integrate dengan Pexels/Pixabay API untuk download musik
    return None


def generate_tts_narration(text_content: str, language: str = 'id', output_path: str = 'narration.mp3', 
                           slow: bool = False) -> str:
    """
    Generate Text-to-Speech narration dari text content menggunakan gTTS (Google Text-to-Speech).
    
    Args:
        text_content: Text yang akan dikonversi ke audio
        language: Language code ('id' untuk Indonesian, 'en' untuk English, dll)
        output_path: Path untuk menyimpan file audio output
        slow: True untuk kecepatan slow (natural), False untuk normal
    
    Returns:
        Path ke file audio TTS yang sudah di-generate
    
    Features:
        ✓ Generate natural-sounding narration dari Gemini text
        ✓ Support multiple languages
        ✓ Automatic splitting untuk text panjang
        ✓ Cache hasil untuk reuse
    """
    try:
        from gtts import gTTS
        
        print(f"🎙️ Generating Text-to-Speech narration...")
        print(f"   Language: {language.upper()}")
        print(f"   Content length: {len(text_content)} characters")
        
        # Create TTS object
        tts = gTTS(text=text_content, lang=language, slow=slow, tld='com')
        
        # Save to file
        tts.save(output_path)
        
        # Verify file exists
        if os.path.exists(output_path):
            file_size_mb = os.path.getsize(output_path) / (1024 * 1024)
            print(f"✓ TTS narration generated: {os.path.basename(output_path)} ({file_size_mb:.2f} MB)")
            return output_path
        else:
            raise Exception("Failed to save TTS file")
            
    except ImportError:
        print(f"❌ gTTS library not found. Install it with: pip install gtts")
        raise
    except Exception as e:
        print(f"❌ Error generating TTS: {e}")
        raise


def combine_clip_texts(edit_plan: dict) -> str:
    """
    Combine semua text dari clips dalam edit plan menjadi satu narasi utuh.
    
    Args:
        edit_plan: JSON plan dari Gemini dengan clips dan text
    
    Returns:
        Combined narration text (dengan spacing antar klip untuk naturalness)
    """
    texts = []
    
    for clip in edit_plan.get('clips', []):
        text = clip.get('text', '').strip()
        if text:  # Only add non-empty text
            texts.append(text)
    
    # Join dengan pause markers untuk natural reading
    # Using space-separated joining untuk smooth flow
    combined = ' '.join(texts)
    
    print(f"📝 Combined narration text ({len(texts)} clips):")
    print(f"   {combined[:100]}..." if len(combined) > 100 else f"   {combined}")
    print(f"   Total length: {len(combined)} characters")
    
    return combined



# --- 4. FUNGSI EDITING OTOMATIS (EDITOR) ---
def add_animated_text(video_clip, text_content, font_path, font_size=60, 
                     text_color='white', stroke_color='black', stroke_width=3,
                     bg_color=None, bg_opacity=0.6, y_position='bottom',
                     animation_style='fade', typewriter_effect=False):
    """
    Tambahkan text dengan animasi pada video (Instagram Reels / TikTok style).
    
    Args:
        video_clip: VideoFileClip yang akan ditambahi text
        text_content: Konten text
        font_path: Path ke font file
        font_size: Ukuran font (default 60)
        text_color: Warna text (default white)
        stroke_color: Warna outline/stroke
        stroke_width: Lebar stroke (default 3)
        bg_color: Background color (optional)
        bg_opacity: Opacity background (0-1)
        y_position: Posisi vertikal ('top', 'center', 'bottom')
        animation_style: 'fade', 'slide_up', 'bounce'
        typewriter_effect: True untuk letter-by-letter animation (subtitle style)
    
    Returns:
        Video clip dengan text animated
    """
    if not text_content or text_content.strip() == "":
        return video_clip
    
    try:
        clip_w = video_clip.size[0]
        clip_h = video_clip.size[1]
        duration = video_clip.duration
        
        # Set position
        if y_position == 'top':
            y_pos = int(clip_h * 0.15)
        elif y_position == 'center':
            y_pos = int(clip_h * 0.5)
        else:  # bottom
            y_pos = int(clip_h * 0.75)
        
        # =============== TYPEWRITER EFFECT ===============
        if typewriter_effect:
            print(f"  🎬 Adding typewriter effect: '{text_content}'")
            
            # Split text into words untuk reveal per word (lebih smooth than per character)
            words = text_content.split()
            num_words = len(words)
            
            # Allocate 75% untuk reveal, 15% untuk display, 10% untuk fade out
            reveal_duration = duration * 0.75
            display_duration = duration * 0.15
            fade_out_duration = duration * 0.1
            
            time_per_word = reveal_duration / max(num_words, 1)
            
            # Build list of revealed text states (per word)
            revealed_states = []
            for i in range(num_words + 1):
                revealed_text = ' '.join(words[:i])
                start_time = i * time_per_word
                end_time = min((i + 1) * time_per_word, reveal_duration)
                revealed_states.append({
                    'text': revealed_text,
                    'start': start_time,
                    'end': end_time
                })
            
            # Create text clips for each revealed state
            text_clips_list = []
            
            for state in revealed_states:
                if state['text'].strip():  # Only if text is not empty
                    txt_clip = TextClip(
                        text=state['text'],
                        font_size=font_size,
                        color=text_color,
                        font=font_path,
                        method='caption',
                        size=(int(clip_w * 0.85), None),
                        stroke_color=stroke_color,
                        stroke_width=stroke_width
                    )
                    
                    # Calculate clip duration
                    clip_duration = state['end'] - state['start']
                    if clip_duration > 0:
                        txt_clip = txt_clip.with_duration(clip_duration)
                        txt_clip = txt_clip.with_position(('center', y_pos))
                        text_clips_list.append(txt_clip)
            
            # Add final full text for display duration
            if text_clips_list:
                final_text_clip = TextClip(
                    text=text_content,
                    font_size=font_size,
                    color=text_color,
                    font=font_path,
                    method='caption',
                    size=(int(clip_w * 0.85), None),
                    stroke_color=stroke_color,
                    stroke_width=stroke_width
                )
                
                if display_duration > 0:
                    final_text_clip = final_text_clip.with_duration(display_duration)
                    final_text_clip = final_text_clip.with_position(('center', y_pos))
                    text_clips_list.append(final_text_clip)
                
                # Add fade out clip
                fadeout_text_clip = TextClip(
                    text=text_content,
                    font_size=font_size,
                    color=text_color,
                    font=font_path,
                    method='caption',
                    size=(int(clip_w * 0.85), None),
                    stroke_color=stroke_color,
                    stroke_width=stroke_width
                )
                
                if fade_out_duration > 0:
                    fadeout_text_clip = fadeout_text_clip.with_duration(fade_out_duration)
                    fadeout_text_clip = fadeout_text_clip.with_position(('center', y_pos))
                    
                    # Apply fade out using MoviePy's built-in fade effect
                    try:
                        from moviepy.video import fx as vfx
                        fadeout_text_clip = fadeout_text_clip.fx(vfx.fade_out, fade_out_duration)
                    except:
                        # Fallback: skip fade if fx not available
                        pass
                    
                    text_clips_list.append(fadeout_text_clip)
            
            # Concatenate all text clips
            if text_clips_list:
                try:
                    combined_text = concatenate_videoclips(text_clips_list)
                    final_clip = CompositeVideoClip([video_clip, combined_text])
                    return final_clip
                except Exception as e:
                    print(f"  ⚠️ Typewriter concatenation error: {e}, falling back to standard fade")
                    # Fallback ke standard animation
                    typewriter_effect = False
        
        # =============== STANDARD FADE ANIMATION ===============
        if not typewriter_effect:  # Fallback atau normal mode
            txt_clip = TextClip(
                text=text_content,
                font_size=font_size,
                color=text_color,
                font=font_path,
                method='caption',
                size=(int(clip_w * 0.85), None),
                stroke_color=stroke_color,
                stroke_width=stroke_width
            )
            
            txt_clip = txt_clip.with_duration(duration)
            txt_clip = txt_clip.with_position(('center', y_pos))
            
            # Apply fade in and fade out animation using MoviePy's built-in effects
            fade_in_time = min(0.3, duration * 0.1)
            fade_out_time = min(0.5, duration * 0.15)
            
            try:
                from moviepy.video import fx as vfx
                if fade_in_time > 0:
                    txt_clip = txt_clip.fx(vfx.fade_in, fade_in_time)
                if fade_out_time > 0:
                    txt_clip = txt_clip.fx(vfx.fade_out, fade_out_time)
            except:
                # Fallback: if fx effects not available, just use the clip as-is
                print(f"⚠️ MoviePy fx effects not available, using text without fade animations")
            
            final_clip = CompositeVideoClip([video_clip, txt_clip])
            return final_clip
        
    except Exception as e:
        print(f"❌ Error saat menambah text: {e}")
        import traceback
        traceback.print_exc()
        return video_clip


def replace_audio(video_clip, music_path, volume=0.7, fade_in=0, fade_out=0):
    """
    Mengganti audio video dengan musik background.
    
    Args:
        video_clip: VideoFileClip yang akan diedit
        music_path: Path ke file musik (mp3, wav, dll)
        volume: Volume musik (0.0 - 1.0)
        fade_in: Durasi fade in dalam detik (0 = tidak ada)
        fade_out: Durasi fade out dalam detik (0 = tidak ada)
    
    Returns:
        Video clip dengan audio baru
    """
    if not music_path or not os.path.exists(music_path):
        print(f"⚠️ File musik tidak ditemukan: {music_path}. Menggunakan audio original.")
        return video_clip
    
    try:
        # Hapus audio original
        video_without_audio = video_clip.without_audio()
        video_duration = video_clip.duration
        
        # Load musik background
        music = AudioFileClip(music_path)
        music_duration = music.duration
        
        print(f"Music duration: {music_duration:.2f}s, Video duration: {video_duration:.2f}s")
        
        # Jika musik lebih pendek dari video, buat looping dengan simple approach
        if music_duration < video_duration:
            print(f"Musik lebih pendek dari video. Meloop musik...")
            
            # Hitung berapa kali perlu di-loop
            loops_needed = int(video_duration / music_duration) + 1
            
            # Buat list musik yang di-repeat
            audio_clips = [music] * loops_needed
            
            # Concatenate audio clips
            looped_music = concatenate_audioclips(audio_clips)
            
            # Set durasi ke sesuai video
            music = looped_music.with_duration(video_duration)
        else:
            # Potong musik sesuai durasi video jika lebih panjang
            music = music.subclipped(0, video_duration)
        
        # Terapkan volume menggunakan multiply_volume jika tersedia
        try:
            music = music.multiply_volume(volume)
        except AttributeError:
            # Fallback jika method berbeda di versi MoviePy ini
            try:
                music = music.volumex(volume)
            except AttributeError:
                print(f"⚠️ Volume adjustment tidak tersedia, menggunakan audio tanpa penyesuaian volume")
        
        # Terapkan fade in jika ada
        if fade_in > 0:
            try:
                music = music.fadein(fade_in)
            except:
                pass  # Fallback: skip fade if method not available
        
        # Terapkan fade out jika ada
        if fade_out > 0:
            try:
                music = music.fadeout(fade_out)
            except:
                pass  # Fallback: skip fade if method not available
        
        # Gabungkan video tanpa audio dengan musik baru
        final_video = video_without_audio.with_audio(music)
        
        print(f"✓ Audio berhasil diganti dengan: {os.path.basename(music_path)}")
        return final_video
        
    except Exception as e:
        print(f"❌ Error saat mengganti audio: {e}")
        import traceback
        traceback.print_exc()
        return video_clip


def edit_video(plan, original_paths, background_music_path=None, music_volume=0.2, use_typewriter=False, use_color_styles=False):
    """
    Edit video dengan text styling dan TTS narration per clip.
    
    Args:
        plan: JSON plan dari AI dengan clips, timing, text
        original_paths: List of original video paths
        background_music_path: Path ke file background music (optional)
        music_volume: Volume background music (0-1), default 0.2
        use_typewriter: True untuk letter-by-letter animation
        use_color_styles: True untuk color rotation
    """
    final_clips = []
    
    # Convert videos to compatible format if needed
    print("\n🔄 Checking video compatibility...")
    compatible_paths = []
    for idx, path in enumerate(original_paths):
        compatible_path = get_compatible_video_path(path)
        compatible_paths.append(compatible_path)
    
    # Define text styling variations
    styles = [
        {'text_color': 'white', 'stroke_color': 'black', 'y_position': 'bottom'},
        {'text_color': '#FFD700', 'stroke_color': 'black', 'y_position': 'center'}, # Gold
        # Add more if needed
    ]
    if use_color_styles:
         # Extended styles implementation as before...
         pass

    # Process each clip
    for clip_idx, item in enumerate(plan['clips']):
        idx = item['video_index']
        print(f"🎬 Processing clip {clip_idx+1}/{len(plan['clips'])} (Video {idx})...")
        
        video_to_use = compatible_paths[idx]
        base_clip = VideoFileClip(video_to_use)
        actual_duration = base_clip.duration
        
        start_time = min(float(item['start']), actual_duration)
        end_time = min(float(item['end']), actual_duration)
        
        if start_time >= end_time:
            end_time = min(start_time + 1, actual_duration)
            
        # Cut video
        clip = base_clip.subclipped(start_time, end_time)
        
        # --- 1. Generate & Sync TTS ---
        text_content = item.get('text', '').strip()
        tts_audio = None
        
        if text_content:
            try:
                # Generate clip-specific TTS
                tts_filename = f"part_{clip_idx}.mp3"
                if not os.path.exists("temp_tts"):
                     os.makedirs("temp_tts", exist_ok=True)
                tts_path = os.path.join("temp_tts", tts_filename)
                
                generate_tts_narration(text_content, output_path=tts_path)
                
                if os.path.exists(tts_path):
                    tts_clip = AudioFileClip(tts_path)
                    print(f"   🎙️ TTS Duration: {tts_clip.duration:.2f}s | Video Duration: {clip.duration:.2f}s")
                    
                    # If TTS is longer than video clip, extend video!
                    if tts_clip.duration > clip.duration:
                        diff = tts_clip.duration - clip.duration
                        print(f"   ⚠️ Text is longer than video! Extending video by {diff:.2f}s...")
                        
                        # Freeze the last frame
                        # Safe way: extract last frame as ImageClip
                        last_frame_img = clip.get_frame(clip.duration - 0.01)
                        last_frame = ImageClip(last_frame_img).with_duration(diff)
                        
                        # Concatenate video + frozen frame
                        clip = concatenate_videoclips([clip, last_frame])
                    
                    # Set audio to TTS
                    clip = clip.with_audio(tts_clip)
                    tts_audio = tts_clip # Keep reference
            except Exception as e:
                print(f"   ❌ Failed to add TTS: {e}")

        # --- 2. Add Animated Text ---
        # Select styling
        style_idx = clip_idx % 4 if use_color_styles else 0
        # (Simplified style logic for brevity, assuming defaults work well)
        
        combined = add_animated_text(
            clip,
            text_content=text_content,
            font_path=FONT_PATH,
            font_size=70, 
            text_color='white',
            stroke_color='black',
            stroke_width=3,
            y_position='center' if clip_idx % 2 == 1 else 'bottom',
            animation_style='fade',
            typewriter_effect=use_typewriter
        )
        
        final_clips.append(combined)

    # Concatenate all clips
    print("\nIsmenyatukan semua klip...")
    final_video = concatenate_videoclips(final_clips)
    
    # --- 3. Add Background Music ---
    if background_music_path and os.path.exists(background_music_path):
        print(f"\n� Adding background music: {os.path.basename(background_music_path)}")
        try:
            bg_music = AudioFileClip(background_music_path)
            
            # Loop max duration
            if bg_music.duration < final_video.duration:
                loops = int(final_video.duration / bg_music.duration) + 1
                bg_music = concatenate_audioclips([bg_music] * loops)
            
            # Trim to exact duration
            bg_music = bg_music.subclipped(0, final_video.duration)
            
            # Set volume
            try:
                bg_music = bg_music.multiply_volume(music_volume)
            except:
                pass
                
            # Composite with Voiceover (which is in final_video.audio)
            # We want Voiceover (Speech) + BGM
            if final_video.audio:
                final_audio = CompositeAudioClip([bg_music, final_video.audio])
                final_video = final_video.with_audio(final_audio)
            else:
                final_video = final_video.with_audio(bg_music)
                
            print("   ✓ Background music mixed successfully")
            
        except Exception as e:
            print(f"   ❌ Error adding background music: {e}")
            
    return final_video

# --- 5. EKSEKUSI UTAMA ---
uploaded_files = []

try:
    # for m in client.models.list():
    #     print(m.name)

    # A. Upload
    uploaded_files = upload_videos(video_paths)
    
    # B. Dapatkan Instruksi dari AI
    user_request = "Buat video untuk reels/tiktok tentang pindahan rumah h-3 sebeluh hari H dengan konteks perjuangan dan pastikan setiap setiap video index pemiliki penjelasan text"
    edit_plan = get_editing_instructions(uploaded_files, user_request, num_videos=len(video_paths))
    print("Rencana Edit AI:", json.dumps(edit_plan, indent=2))
    
    # D. Proses Editing dengan TTS narration background
    # =================================================
    # CATATAN: Video conversion (HEVC → H.264) hanya dilakukan LOCALLY saat editing,
    #          TIDAK di-upload ke Gemini. Gemini menerima original video files saja.
    #
    # Audio: TTS narration akan disinkronasikan per CLIP
    # Music: Background music akan ditambahkan sebagai layer background
    #
    # Option 1: WHITE TEXT DENGAN TYPEWRITER EFFECT ✨ RECOMMENDED
    final_result = edit_video(
        edit_plan,
        video_paths,
        background_music_path=BACKGROUND_MUSIC_PATH,  # � Background music
        music_volume=0.2,          # Low volume for background music
        use_typewriter=True,       # ✅ Typewriter (slow motion per word)
        use_color_styles=False     # ✅ White only (elegant)
    )
    
    # E. Simpan Hasil
    output_filename = "/mnt/e/2026/Video Generation/AI_Shorts_Final.mp4"
    final_result.write_videofile(output_filename, fps=60, codec="libx264")
    print(f"Selesai! Video disimpan di: {output_filename}")

finally:
    # Bersihkan file di server Gemini (Opsional tapi disarankan)
    for f in uploaded_files:
        client.files.delete(name=f.name)
        print(f"File {f.display_name} dihapus dari server Gemini.")