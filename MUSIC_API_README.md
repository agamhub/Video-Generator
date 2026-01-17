"""
╔════════════════════════════════════════════════════════════════════════════╗
║     MUSIK API INTEGRATION - QUICK START GUIDE 🎵                          ║
║                                                                            ║
║  Gunakan trending musik dari Spotify, Instagram, TikTok, YouTube          ║
║  secara otomatis dalam video generation!                                  ║
╚════════════════════════════════════════════════════════════════════════════╝
"""

# ═══════════════════════════════════════════════════════════════════════════════
# QUICK START (3 LANGKAH)
# ═══════════════════════════════════════════════════════════════════════════════

QUICK_START = """

QUICK START - 3 LANGKAH (5 MENIT)
══════════════════════════════════

1️⃣  GET SPOTIFY CREDENTIALS (2 min)
   ├─ Go to: https://developer.spotify.com/dashboard
   ├─ Login/signup
   ├─ Create app
   ├─ Copy Client ID & Secret
   └─ [DONE!]

2️⃣  ADD TO .env (1 min)
   ├─ Open: .env
   ├─ Add:
   │  SPOTIFY_CLIENT_ID=your_id
   │  SPOTIFY_CLIENT_SECRET=your_secret
   └─ Save

3️⃣  UPDATE sort_video_generator.py (1 min)
   ├─ Find:  USE_TRENDING_MUSIC = False
   ├─ Change to: USE_TRENDING_MUSIC = True
   ├─ Set: TRENDING_PLATFORM = "spotify"
   ├─ Set: MUSIC_COUNTRY = "ID"
   └─ Save

4️⃣  RUN! 🚀
   └─ python sort_video_generator.py

✨ DONE! Video akan auto-use trending musik dari Spotify!


═════════════════════════════════════════════════════════════════════════════════
SUPPORTED PLATFORMS
═════════════════════════════════════════════════════════════════════════════════

✓ SPOTIFY (Recommended)
  ├─ Trending charts
  ├─ Popular tracks
  ├─ 30-second preview (perfect!)
  └─ 150+ countries support

✓ INSTAGRAM / FACEBOOK REELS
  ├─ Via Spotify trending
  ├─ Instagram popular music
  └─ Reels-optimized

✓ TIKTOK
  ├─ Trending sounds
  ├─ Viral charts
  └─ Requires RapidAPI

✓ YOUTUBE MUSIC
  ├─ Direct search
  ├─ Music videos
  └─ Requires YouTube API


═════════════════════════════════════════════════════════════════════════════════
KONFIGURASI OPTIONS
═════════════════════════════════════════════════════════════════════════════════

di sort_video_generator.py:

USE_TRENDING_MUSIC = False  # Set True untuk enable
TRENDING_PLATFORM = "spotify"  # Options: 'spotify', 'instagram', 'tiktok', 'youtube'
MUSIC_COUNTRY = "ID"  # Country code (ID, US, SG, MY, PH, dll)
MUSIC_CACHE_DIR = "/mnt/e/2026/Music/trending/"  # Cache folder


═════════════════════════════════════════════════════════════════════════════════
COUNTRY CODES
═════════════════════════════════════════════════════════════════════════════════

Popular countries:
├─ ID = Indonesia 🇮🇩
├─ US = United States 🇺🇸
├─ BR = Brazil 🇧🇷
├─ IN = India 🇮🇳
├─ SG = Singapore 🇸🇬
├─ MY = Malaysia 🇲🇾
├─ TH = Thailand 🇹🇭
├─ PH = Philippines 🇵🇭
├─ GB = United Kingdom 🇬🇧
├─ DE = Germany 🇩🇪
├─ FR = France 🇫🇷
├─ JP = Japan 🇯🇵
├─ KR = South Korea 🇰🇷
├─ MX = Mexico 🇲🇽
└─ AU = Australia 🇦🇺

Full list: https://www.iso.org/obp/ui/#search


═════════════════════════════════════════════════════════════════════════════════
USAGE EXAMPLES
═════════════════════════════════════════════════════════════════════════════════

EXAMPLE 1: Langsung dengan Sort Video Generator (easiest)
─────────────────────────────────────────────────────────

# Edit sort_video_generator.py:
USE_TRENDING_MUSIC = True
TRENDING_PLATFORM = "spotify"
MUSIC_COUNTRY = "ID"

# Run:
python sort_video_generator.py

# Video akan auto-use trending musik! 🎵


EXAMPLE 2: Manual - List Trending
──────────────────────────────────

from music_api_fetcher import list_trending_music

# Show top 15 trending
list_trending_music('spotify', 'ID')


EXAMPLE 3: Manual - Get & Download
───────────────────────────────────

from music_api_fetcher import MusicSearchManager

manager = MusicSearchManager()

# Get trending
tracks = manager.get_trending_for_platform('spotify', 'ID', limit=5)

# Download first track
if tracks[0]['preview_url']:
    manager.spotify.download_preview(
        tracks[0]['preview_url'],
        'Music/my_music.mp3'
    )


EXAMPLE 4: Search Specific Artist
──────────────────────────────────

from music_api_fetcher import MusicSearchManager

manager = MusicSearchManager()

# Search
results = manager.search_music('Billie Eilish')

# Show results
for track in results[:5]:
    print(f"{track['name']} - {track['artist']}")


EXAMPLE 5: Auto-Download Multiple Countries
────────────────────────────────────────────

from music_api_fetcher import MusicSearchManager

manager = MusicSearchManager()

# Download trending dari 3 negara
for country in ['ID', 'US', 'BR']:
    files = manager.download_trending_music('spotify', country)


═════════════════════════════════════════════════════════════════════════════════
SETUP DETAIL UNTUK SETIAP PLATFORM
═════════════════════════════════════════════════════════════════════════════════

SPOTIFY SETUP
─────────────

1. Go to: https://developer.spotify.com/dashboard
2. Click "Create an App"
3. Accept terms & create
4. Copy Client ID
5. Click "Show Client Secret"
6. Copy Client Secret
7. Add to .env:
   SPOTIFY_CLIENT_ID=your_id
   SPOTIFY_CLIENT_SECRET=your_secret


YOUTUBE SETUP
─────────────

1. Go to: https://console.cloud.google.com
2. Create new project
3. Search: "YouTube Data API v3"
4. Click Enable
5. Go to Credentials
6. Create API Key
7. Add to .env:
   YOUTUBE_API_KEY=your_key


TIKTOK SETUP (RapidAPI)
──────────────────────

1. Go to: https://rapidapi.com/tstewart161/api/tiktok-api
2. Subscribe (free plan available)
3. Copy API Key
4. Add to .env:
   RAPIDAPI_KEY=your_key


═════════════════════════════════════════════════════════════════════════════════
FITUR & KEUNTUNGAN
═════════════════════════════════════════════════════════════════════════════════

✓ AUTO-FETCH TRENDING
  └─ Musik selalu up-to-date dengan trends

✓ PLATFORM-SPECIFIC
  └─ Optimized untuk Instagram, TikTok, YouTube

✓ PREVIEW SUPPORT
  └─ 30-second preview (perfect untuk shorts)

✓ MULTI-COUNTRY
  └─ Support 150+ negara

✓ ERROR HANDLING
  └─ Fallback ke local file jika API fails

✓ CACHING
  └─ Avoid re-download & API calls

✓ SMART SELECTION
  └─ Filter by popularity, genre, dll

✓ BATCH PROCESSING
  └─ Download multiple tracks sekaligus


═════════════════════════════════════════════════════════════════════════════════
TROUBLESHOOTING
═════════════════════════════════════════════════════════════════════════════════

❌ "Credentials tidak ditemukan"
   ✅ Check .env file
   ✅ Pastikan format benar:
      SPOTIFY_CLIENT_ID=value
      (tidak boleh ada quotes)

❌ "Failed to authenticate"
   ✅ Verify Client ID & Secret correct
   ✅ Check tidak ada whitespace
   ✅ Regenerate credentials jika perlu

❌ "No preview available"
   ✅ Some songs don't have preview
   ✅ Try search lagu lain
   ✅ Most popular songs memiliki preview

❌ "Import error: requests not found"
   ✅ Install: pip install requests

❌ "Rate limit exceeded"
   ✅ Wait a few minutes
   ✅ Upgrade API plan jika perlu

❌ "Connection error"
   ✅ Check internet connection
   ✅ Try different country
   ✅ Use VPN jika diperlukan


═════════════════════════════════════════════════════════════════════════════════
FILE REFERENCE
═════════════════════════════════════════════════════════════════════════════════

NEW FILES:
├─ music_api_fetcher.py        (Main API integration)
├─ MUSIC_API_SETUP.py          (Setup instructions)
├─ MUSIC_API_EXAMPLES.py       (10+ examples)
└─ MUSIC_API_README.md         (This file)

MODIFIED FILES:
├─ sort_video_generator.py     (Added API integration)
├─ requirements.txt            (Added 'requests')
└─ .env                        (Add API credentials)


═════════════════════════════════════════════════════════════════════════════════
BEST PRACTICES
═════════════════════════════════════════════════════════════════════════════════

1. SECURITY
   ✓ Never commit .env to git
   ✓ Keep API keys private
   ✓ Regenerate jika compromised

2. PERFORMANCE
   ✓ Cache downloaded music
   ✓ Batch fetch jika banyak
   ✓ Use free tiers wisely

3. QUALITY
   ✓ Test musik sebelum use
   ✓ Check preview quality
   ✓ Monitor API responses

4. ERROR HANDLING
   ✓ Always provide fallback
   ✓ Log API errors
   ✓ Handle network issues

5. RATE LIMITS
   ✓ Respect API quotas
   ✓ Implement caching
   ✓ Upgrade plan jika perlu


═════════════════════════════════════════════════════════════════════════════════
FLOW DIAGRAM
═════════════════════════════════════════════════════════════════════════════════

sort_video_generator.py
    ↓
    [USE_TRENDING_MUSIC = True?]
    ├─ YES → get_trending_music()
    │        ↓
    │        MusicSearchManager
    │        ↓
    │        SpotifyMusicFetcher
    │        ↓
    │        [Download Preview]
    │        ↓
    │        Music File
    │        ↓
    │        edit_video() ← Use trending musik
    │
    └─ NO → Use BACKGROUND_MUSIC_PATH (local file)
           ↓
           edit_video() ← Use local musik


═════════════════════════════════════════════════════════════════════════════════
NEXT STEPS
═════════════════════════════════════════════════════════════════════════════════

1. ✅ Setup Spotify credentials (5 min)
2. ✅ Add to .env (1 min)
3. ✅ Update sort_video_generator.py (1 min)
4. ✅ Run & enjoy! 🎵

For more details:
├─ MUSIC_API_SETUP.py      (Step-by-step setup)
├─ MUSIC_API_EXAMPLES.py   (10+ code examples)
├─ music_api_fetcher.py    (API reference)
└─ README.md               (General docs)


═════════════════════════════════════════════════════════════════════════════════

🎉 YOU'RE READY! 🎉

Set USE_TRENDING_MUSIC = True dan jalankan sort_video_generator.py!

Video Anda akan otomatis menggunakan trending musik dari Spotify! 🎵

═════════════════════════════════════════════════════════════════════════════════
"""

if __name__ == "__main__":
    print(QUICK_START)
