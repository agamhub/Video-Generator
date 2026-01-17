"""
INTEGRATION GUIDE - Cara mengintegrasikan audio/musik features
ke dalam project Anda yang sudah ada
"""

# ============================================================
# SKENARIO 1: Video Generator dengan AI + Musik
# (Seperti kode yang sudah ada)
# ============================================================

"""
File: sort_video_generator.py

Perubahan yang dibuat:
✅ Import AudioFileClip, CompositeAudioClip
✅ Tambah BACKGROUND_MUSIC_PATH config
✅ Buat function replace_audio() untuk ganti musik
✅ Update edit_video() untuk support musik

Penggunaan:
    final_video = edit_video(
        edit_plan,
        video_paths,
        music_path=BACKGROUND_MUSIC_PATH,
        music_volume=0.7
    )
"""


# ============================================================
# SKENARIO 2: Simple Standalone Usage
# (Untuk script standalone tanpa AI)
# ============================================================

from audio_processor import AudioProcessor
from moviepy import VideoFileClip

def simple_video_with_music():
    """Contoh sederhana: Load video + ganti musik + save"""
    
    processor = AudioProcessor()
    video = VideoFileClip("input.mp4")
    
    # Ganti musik
    result = processor.replace_background_music(
        video,
        "background_music.mp3",
        volume=0.7,
        fade_in=0.5,
        fade_out=1.0
    )
    
    # Save
    result.write_videofile("output.mp4", fps=30, codec="libx264")

# Jalankan: python script.py


# ============================================================
# SKENARIO 3: Batch Processing Multiple Videos
# ============================================================

import os
from audio_processor import AudioProcessor, MusicLibrary

def batch_add_music(video_folder, music_path, output_folder):
    """Process banyak video sekaligus"""
    
    processor = AudioProcessor()
    
    # Scan video folder
    videos = [f for f in os.listdir(video_folder) 
              if f.endswith(('.mp4', '.avi', '.mov'))]
    
    print(f"Ditemukan {len(videos)} video untuk diproses")
    
    for i, video_file in enumerate(videos, 1):
        input_path = os.path.join(video_folder, video_file)
        output_path = os.path.join(output_folder, f"processed_{video_file}")
        
        print(f"\n[{i}/{len(videos)}] Processing: {video_file}")
        
        try:
            from moviepy import VideoFileClip
            video = VideoFileClip(input_path)
            result = processor.replace_background_music(video, music_path, volume=0.7)
            result.write_videofile(output_path, fps=30)
            print(f"✓ Selesai: {output_path}")
        except Exception as e:
            print(f"❌ Error: {e}")

# Penggunaan:
# batch_add_music(
#     "videos/input/",
#     "music/background.mp3",
#     "videos/output/"
# )


# ============================================================
# SKENARIO 4: Web App Integration (Flask/Django)
# ============================================================

"""
Flask Example:

from flask import Flask, request, send_file
from audio_processor import AudioProcessor
from moviepy import VideoFileClip
import os

app = Flask(__name__)
processor = AudioProcessor()

@app.route('/api/add-music', methods=['POST'])
def add_music():
    # Get uploaded video
    video_file = request.files['video']
    music_file = request.files['music']
    volume = float(request.form.get('volume', 0.7))
    
    # Simpan temporary
    video_path = f"temp/{video_file.filename}"
    music_path = f"temp/{music_file.filename}"
    
    video_file.save(video_path)
    music_file.save(music_path)
    
    # Process
    video = VideoFileClip(video_path)
    result = processor.replace_background_music(video, music_path, volume=volume)
    
    # Save output
    output_path = f"output/{video_file.filename}"
    result.write_videofile(output_path, fps=30)
    
    # Return file
    return send_file(output_path, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)
"""


# ============================================================
# SKENARIO 5: Desktop App Integration (Tkinter/PyQt)
# ============================================================

"""
Tkinter Example:

import tkinter as tk
from tkinter import filedialog
from audio_processor import AudioProcessor
from moviepy import VideoFileClip
import threading

class VideoEditorApp:
    def __init__(self, root):
        self.root = root
        self.processor = AudioProcessor()
        
        # UI Components
        tk.Button(root, text="Select Video", 
                  command=self.select_video).pack()
        tk.Button(root, text="Select Music", 
                  command=self.select_music).pack()
        tk.Scale(root, from_=0, to=100, orient='horizontal',
                 label="Music Volume").pack()
        tk.Button(root, text="Process", 
                  command=self.process_video).pack()
    
    def select_video(self):
        self.video_path = filedialog.askopenfilename(
            filetypes=[("Video files", "*.mp4 *.avi")]
        )
    
    def select_music(self):
        self.music_path = filedialog.askopenfilename(
            filetypes=[("Audio files", "*.mp3 *.wav")]
        )
    
    def process_video(self):
        # Run in thread to prevent UI freeze
        thread = threading.Thread(target=self._do_process)
        thread.start()
    
    def _do_process(self):
        volume = self.volume_scale.get() / 100
        video = VideoFileClip(self.video_path)
        result = self.processor.replace_background_music(
            video, self.music_path, volume=volume
        )
        result.write_videofile("output.mp4", fps=30)
"""


# ============================================================
# SKENARIO 6: Command-Line Interface (CLI)
# ============================================================

"""
CLI Example using Click library:

import click
from audio_processor import AudioProcessor
from moviepy import VideoFileClip

@click.group()
def cli():
    pass

@cli.command()
@click.option('--input', '-i', required=True, help='Input video path')
@click.option('--music', '-m', required=True, help='Background music path')
@click.option('--output', '-o', default='output.mp4', help='Output path')
@click.option('--volume', '-v', default=0.7, type=float, help='Music volume (0-1)')
@click.option('--fade-in', default=0.5, type=float, help='Fade in duration')
@click.option('--fade-out', default=1.0, type=float, help='Fade out duration')
def replace(input, music, output, volume, fade_in, fade_out):
    '''Replace video background music'''
    
    processor = AudioProcessor()
    video = VideoFileClip(input)
    
    click.echo("Processing...")
    result = processor.replace_background_music(
        video, music, volume=volume, 
        fade_in=fade_in, fade_out=fade_out
    )
    result.write_videofile(output, fps=30)
    click.echo(f"✓ Selesai! Output: {output}")

@cli.command()
@click.option('--input', '-i', required=True)
@click.option('--music', '-m', required=True)
@click.option('--output', '-o', default='output.mp4')
@click.option('--voice-vol', default=0.4, type=float)
@click.option('--music-vol', default=0.6, type=float)
def blend(input, music, output, voice_vol, music_vol):
    '''Blend video audio with background music'''
    
    processor = AudioProcessor()
    video = VideoFileClip(input)
    
    click.echo("Blending audio...")
    result = processor.blend_audio(
        video, music,
        voice_volume=voice_vol,
        music_volume=music_vol
    )
    result.write_videofile(output, fps=30)
    click.echo(f"✓ Selesai! Output: {output}")

if __name__ == '__main__':
    cli()

# Penggunaan:
# python cli.py replace -i video.mp4 -m music.mp3 -v 0.7
# python cli.py blend -i video.mp4 -m music.mp3 --voice-vol 0.4
"""


# ============================================================
# SKENARIO 7: Video Editing Pipeline
# ============================================================

def video_processing_pipeline(input_video, output_video, 
                              music_path=None, platform='instagram'):
    """
    Complete pipeline: Load -> Edit -> Add Music -> Save
    """
    from moviepy import VideoFileClip, concatenate_videoclips
    from audio_processor import AudioProcessor, get_preset_config
    
    processor = AudioProcessor()
    
    print("1. Loading video...")
    video = VideoFileClip(input_video)
    
    print("2. Editing video...")
    # Bisa tambah effects, crop, resize, dll di sini
    
    print("3. Adding background music...")
    if music_path:
        config = get_preset_config(platform)
        if config:
            video = processor.replace_background_music(
                video, music_path,
                volume=config.get('music_volume', 0.7),
                fade_in=config.get('fade_in', 0.5),
                fade_out=config.get('fade_out', 1.0)
            )
    
    print("4. Saving video...")
    video.write_videofile(output_video, fps=60, codec="libx264")
    
    print(f"✓ Done! Output: {output_video}")

# Penggunaan:
# video_processing_pipeline(
#     "input.mp4",
#     "output.mp4",
#     music_path="music.mp3",
#     platform="tiktok"
# )


# ============================================================
# SKENARIO 8: Real-time Audio Effects
# ============================================================

def apply_audio_effects(video_clip, effects_list):
    """
    Apply multiple audio effects in sequence
    effects_list = [
        {'type': 'volume', 'value': 0.8},
        {'type': 'fade_in', 'value': 0.5},
        {'type': 'fade_out', 'value': 1.0},
    ]
    """
    from audio_processor import AudioProcessor
    
    processor = AudioProcessor()
    result = video_clip
    
    for effect in effects_list:
        effect_type = effect['type']
        value = effect['value']
        
        if effect_type == 'volume':
            result = processor.adjust_volume(result, volume=value)
        elif effect_type == 'fade_in':
            result.audio = result.audio.audio_fadein(value)
        elif effect_type == 'fade_out':
            result.audio = result.audio.audio_fadeout(value)
        elif effect_type == 'remove':
            result = processor.remove_audio(result)
    
    return result


# ============================================================
# TIPS INTEGRASI
# ============================================================

INTEGRATION_TIPS = """
✅ BEST PRACTICES

1. IMPORTS
   - Import hanya function yang dibutuhkan
   - Use: from audio_processor import AudioProcessor
   - Avoid: import *

2. ERROR HANDLING
   - Always gunakan try-except untuk file operations
   - Check path existence sebelum process
   - Validate user inputs

3. PERFORMANCE
   - Use threading untuk long-running tasks
   - Don't block UI saat processing
   - Batch similar operations

4. CODE ORGANIZATION
   - Pisahkan video processing logic dari UI
   - Use configuration objects untuk settings
   - Create reusable pipeline functions

5. TESTING
   - Test dengan small sample videos first
   - Verify output quality
   - Check file sizes

6. DOCUMENTATION
   - Document custom functions
   - Add type hints
   - Include usage examples
"""

print(INTEGRATION_TIPS)


# ============================================================
# TROUBLESHOOTING INTEGRASI
# ============================================================

INTEGRATION_ISSUES = {
    'ImportError: cannot import AudioProcessor': 
        'Audio_processor.py harus di folder yang sama atau di PYTHONPATH',
    
    'MoviePy error - ffmpeg not found':
        'Install ffmpeg: pip install imageio-ffmpeg',
    
    'Out of memory with large videos':
        'Gunakan smaller resolution atau process in chunks',
    
    'Audio not synced after blending':
        'Pastikan musik duration cukup panjang atau bisa di-loop',
    
    'Slow rendering':
        'Reduce FPS (30 instead 60), use H.264, atau split into clips',
}

for issue, solution in INTEGRATION_ISSUES.items():
    print(f"\n❓ {issue}\n  ✅ {solution}")


if __name__ == "__main__":
    print("=" * 70)
    print("INTEGRATION GUIDE - Panduan Integrasi Audio/Musik Features")
    print("=" * 70)
    print("\nPilih skenario yang sesuai dengan kebutuhan Anda!")
    print("\nSkenario tersedia:")
    print("1. Video Generator + AI + Musik")
    print("2. Standalone Script")
    print("3. Batch Processing")
    print("4. Web App (Flask)")
    print("5. Desktop App (Tkinter)")
    print("6. CLI Tool")
    print("7. Video Pipeline")
    print("8. Real-time Effects")
    print("\nLihat kode di atas untuk detail implementasi!")
