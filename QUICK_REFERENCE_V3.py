#!/usr/bin/env python3
"""
QUICK REFERENCE - Video Generator v3 Improvements
Panduan singkat untuk menggunakan improvements terbaru
"""

# ============================================================================
# 1. TEXT STYLING SYSTEM
# ============================================================================
"""
Text sekarang memiliki dynamic styling dengan color rotation:

Clip 1: Orange (#FF6B35) + Black outline (4px)
Clip 2: Gold (#FFD700) + Black outline (4px)
Clip 3: Deep Pink (#FF1493) + Black outline (4px)
Clip 4: Cyan (#00D9FF) + Black outline (4px)
... pattern berulang

Font Size: 70-75px (lebih besar & readable)
Position: Flexible (top/center/bottom)
Animation: Smooth fade in/out
"""

# Customization contoh:
text_styles = [
    {
        'font_size': 75,
        'text_color': 'white',
        'stroke_color': '#FF6B35',  # Orange
        'stroke_width': 4,
        'y_position': 'bottom',
        'animation': 'fade'
    },
    # ... lebih banyak styles ...
]

# ============================================================================
# 2. MUSIC SELECTION (SMART FALLBACK)
# ============================================================================
"""
Musik sekarang menggunakan smart fallback system:

Priority 1: Trending Music dari API
   ├─ Fetch dari Last.fm (recommended)
   └─ atau Shazam

Priority 2: Local Music File
   └─ BACKGROUND_MUSIC_PATH

Priority 3: Original Video Audio
   └─ Jika tidak ada musik available
"""

# Configuration:
USE_TRENDING_MUSIC = True              # Enable trending music
TRENDING_PLATFORM = "lastfm"           # 'lastfm' or 'shazam'
MUSIC_COUNTRY = "ID"                   # Country code
BACKGROUND_MUSIC_PATH = "/path/to/music.mp3"  # Fallback local musik

# Usage:
# Script akan otomatis call: get_best_music_path()
# yang handle semua fallback logic

# ============================================================================
# 3. TEXT ANIMATION STYLES
# ============================================================================
"""
Available animation styles:

1. 'fade' - Standard fade in/out (default)
   - Smooth opacity fade
   - Best untuk most content

2. 'slide_up' - Slide up dengan fade
   - Entry dari bawah
   - Good untuk dynamic clips

3. 'bounce' - Bounce pada entry
   - Spring effect
   - Fun untuk playful content
"""

# ============================================================================
# 4. POSITIONING OPTIONS
# ============================================================================
"""
Text dapat positioned di:

'top'    - 15% dari top
'center' - Di tengah
'bottom' - 75% dari top (recommended)
"""

# ============================================================================
# 5. RUNNING THE SCRIPT
# ============================================================================
"""
Normal execution:
    $ python sort_video_generator.py

Output:
    ✓ Detect video codec & convert jika needed
    ✓ Apply text styling dengan animation
    ✓ Fetch trending music info
    ✓ Fallback ke local music
    ✓ Generate final MP4 (1920x1080, 60fps)
"""

# ============================================================================
# 6. MAIN DIFFERENCES FROM PREVIOUS VERSION
# ============================================================================
"""
BEFORE (v2):
- Text: Simple white, fixed position 1400px
- Style: No variation, plain appearance
- Animation: None
- Music: Only local file
- Text Issues: Could be cut off

AFTER (v3):
✅ Text: Colorful, dynamic, repositionable
✅ Style: 4 different color schemes (rotated)
✅ Animation: Smooth fade in/out
✅ Music: Smart fallback (Trending → Local → Original)
✅ Text Issues: Fixed! Proper padding & sizing
"""

# ============================================================================
# 7. KEY FUNCTIONS
# ============================================================================
"""
add_animated_text(
    video_clip,           # VideoFileClip
    text_content,         # String
    font_path,            # Path ke font
    font_size=60,         # 70-75 recommended
    text_color='white',   # Warna text
    stroke_color='black', # Outline color
    stroke_width=3,       # 4 recommended
    y_position='bottom',  # Positioning
    animation_style='fade' # Animation type
)

get_best_music_path(
    use_trending=False,
    trending_platform='lastfm',
    country='ID',
    local_music_path=None
)
-> Returns: path to music atau None
"""

# ============================================================================
# 8. CONFIGURATION TIPS
# ============================================================================
"""
Untuk customize output:

Text Styling:
  - Edit text_styles array di edit_video()
  - Ubah font_size, colors, positions, animations

Music:
  - Set USE_TRENDING_MUSIC = True/False
  - Ubah TRENDING_PLATFORM = 'lastfm' atau 'shazam'
  - Set MUSIC_COUNTRY = 'ID', 'US', 'SG', dll
  - Update BACKGROUND_MUSIC_PATH = path/to/music

Video:
  - FONT_PATH = path/ke/font
  - VIDEO_FOLDER = path/ke/videos
"""

# ============================================================================
# 9. VIDEO OUTPUT SPECS
# ============================================================================
"""
Format: MP4 (H.264 codec)
Resolution: 1920 x 1080
Aspect Ratio: 9:16 (vertical)
FPS: 60
Duration: ~30-50 detik (Shorts format)

Perfect untuk:
✅ Instagram Reels
✅ TikTok
✅ YouTube Shorts
✅ Vertical video platforms
"""

# ============================================================================
# 10. TROUBLESHOOTING
# ============================================================================
"""
Text terpotong:
→ Check width di add_animated_text (85% default)
→ Reduce font_size
→ Change y_position

Music tidak terdengar:
→ Check BACKGROUND_MUSIC_PATH exist
→ Check console output untuk music source
→ Verify file format (MP3/WAV)

Video not converting:
→ Check ffmpeg installed
→ Check video codec (HEVC/H.264)
→ Check disk space
"""

# ============================================================================
# 11. CONSOLE OUTPUT EXAMPLE
# ============================================================================
"""
Expected output:

🔄 Checking video compatibility...
  ℹ️ Detected codec: HEVC
  🔄 Converting ... (HEVC → H.264)...
  ✓ Converted successfully...

Memproses klip dari video 0...
Memproses klip dari video 1...
Memproses klip dari video 2...

🎵 Fetching trending music info from LASTFM...
✓ Trending: Song Name - Artist Name
⚠️ Note: Using local background music instead

Menyatukan semua klip...
✓ Audio berhasil diganti dengan: background_music.mp3

Selesai! Video disimpan di: .../AI_Shorts_Final.mp4
"""

# ============================================================================

print(__doc__)
