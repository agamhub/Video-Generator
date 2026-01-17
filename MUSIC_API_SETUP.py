"""
MUSIK API INTEGRATION - Panduan Lengkap
Fetch trending musik dari Spotify, TikTok, Instagram, YouTube
"""

# ═══════════════════════════════════════════════════════════════════════════════
# SETUP GUIDE
# ═══════════════════════════════════════════════════════════════════════════════

SETUP_GUIDE = """

╔════════════════════════════════════════════════════════════════════════════╗
║            MUSIK API INTEGRATION - SETUP INSTRUCTIONS                     ║
╚════════════════════════════════════════════════════════════════════════════╝

OVERVIEW:
─────────
Fitur baru yang memungkinkan Anda menggunakan trending musik dari:
✓ Spotify (recommended)
✓ Instagram / Facebook Reels
✓ TikTok Trending
✓ YouTube Music

Musik diunduh sebagai preview 30-detik (perfect untuk social media!)


═════════════════════════════════════════════════════════════════════════════════
OPTION 1: SPOTIFY (RECOMMENDED) ⭐
═════════════════════════════════════════════════════════════════════════════════

STEP 1: Create Spotify Developer Account
────────────────────────────────────────
1. Go to: https://developer.spotify.com/dashboard
2. Click "Sign Up" (or login if you already have account)
3. Accept terms & create account
4. Go to Dashboard

STEP 2: Create App
──────────────────
1. Click "Create an App"
2. Name: "Video Generator"
3. Accept terms
4. Create app

STEP 3: Get Credentials
────────────────────────
1. Open your app
2. Copy: Client ID
3. Click "Show Client Secret"
4. Copy: Client Secret

STEP 4: Add to .env
────────────────────
Open .env file & add:

    SPOTIFY_CLIENT_ID=your_client_id_here
    SPOTIFY_CLIENT_SECRET=your_client_secret_here

Example:
    SPOTIFY_CLIENT_ID=abcd1234efgh5678ijkl9012
    SPOTIFY_CLIENT_SECRET=xyz9876543210abc

STEP 5: Test Setup
───────────────────
python -c "from music_api_fetcher import SpotifyMusicFetcher; s = SpotifyMusicFetcher(); print('Connected!' if s.access_token else 'Failed')"


═════════════════════════════════════════════════════════════════════════════════
OPTION 2: YOUTUBE MUSIC API
═════════════════════════════════════════════════════════════════════════════════

STEP 1: Enable YouTube Data API
────────────────────────────────
1. Go to: https://console.cloud.google.com/
2. Create new project (name: "Video Generator")
3. Search for "YouTube Data API v3"
4. Click "Enable"

STEP 2: Create API Key
──────────────────────
1. Go to "Credentials"
2. Click "Create Credentials" → "API Key"
3. Copy API Key

STEP 3: Add to .env
────────────────────
    YOUTUBE_API_KEY=your_api_key_here

STEP 4: Quota Note
───────────────────
⚠️ YouTube API has daily quota (10,000 units per day)
   - Each search = 100 units
   - Get 100+ searches per day


═════════════════════════════════════════════════════════════════════════════════
OPTION 3: TIKTOK TRENDING (via RapidAPI)
═════════════════════════════════════════════════════════════════════════════════

STEP 1: Subscribe to TikTok API
────────────────────────────────
1. Go to: https://rapidapi.com/tstewart161/api/tiktok-api
2. Click "Subscribe"
3. Choose "Free Plan" (limited requests)

STEP 2: Get API Key
────────────────────
1. Copy your "X-RapidAPI-Key"

STEP 3: Add to .env
────────────────────
    RAPIDAPI_KEY=your_api_key_here

STEP 4: Note
─────────────
Free plan provides limited requests
For production, upgrade to paid plan


═════════════════════════════════════════════════════════════════════════════════
BAGAIMANA MENGGUNAKANNYA?
═════════════════════════════════════════════════════════════════════════════════

METHOD 1: Auto-fetch Trending Music
──────────────────────────────────────

Edit sort_video_generator.py:

    USE_TRENDING_MUSIC = True  # Enable trending music fetcher
    TRENDING_PLATFORM = "spotify"  # atau 'youtube', 'tiktok'
    MUSIC_COUNTRY = "ID"  # Country code (ID, US, SG, MY, PH, etc)

Jalankan:
    python sort_video_generator.py

Video akan otomatis menggunakan trending musik dari platform yang dipilih!


METHOD 2: Manual Music Search
──────────────────────────────

from music_api_fetcher import MusicSearchManager

manager = MusicSearchManager()

# Get trending
trending = manager.get_trending_for_platform('spotify', 'ID', limit=10)

# Search specific music
results = manager.search_music("Alan Walker")

# Download trending
files = manager.download_trending_music('instagram', 'ID', output_dir='Music/')


METHOD 3: List Available Music
───────────────────────────────

from music_api_fetcher import list_trending_music

list_trending_music('instagram', 'ID')  # Display top 15 trending


═════════════════════════════════════════════════════════════════════════════════
CONTOH PENGGUNAAN
═════════════════════════════════════════════════════════════════════════════════

EXAMPLE 1: Fetch Spotify Trending
──────────────────────────────────

from music_api_fetcher import MusicSearchManager

manager = MusicSearchManager()

# Get trending Indonesia
tracks = manager.get_trending_for_platform(
    platform='spotify',
    country='ID',
    limit=5
)

print("Top 5 Trending Songs:")
for i, track in enumerate(tracks, 1):
    print(f"{i}. {track['name']} - {track['artist']}")
    print(f"   Popularity: {track['popularity']}")


EXAMPLE 2: Search & Download Music
────────────────────────────────────

from music_api_fetcher import MusicSearchManager

manager = MusicSearchManager()

# Search Alan Walker
results = manager.search_music('Alan Walker', platform='spotify')

# Download first result
if results[0]['preview_url']:
    manager.spotify.download_preview(
        results[0]['preview_url'],
        'Music/alan_walker.mp3'
    )


EXAMPLE 3: Get Platform-Specific Trending
──────────────────────────────────────────

from music_api_fetcher import list_trending_music

# Instagram trending Indonesia
list_trending_music('instagram', 'ID')

# TikTok viral worldwide
list_trending_music('tiktok', 'US')

# YouTube trending
list_trending_music('youtube', 'SG')


EXAMPLE 4: Integration dengan Main Script
──────────────────────────────────────────

# Di sort_video_generator.py

USE_TRENDING_MUSIC = True
TRENDING_PLATFORM = "spotify"
MUSIC_COUNTRY = "ID"

# Jalankan, musik akan auto-fetched & digunakan!


═════════════════════════════════════════════════════════════════════════════════
SUPPORTED COUNTRIES
═════════════════════════════════════════════════════════════════════════════════

Spotify Viral Charts tersedia untuk:

ID = Indonesia
US = United States
GB = United Kingdom
BR = Brazil
FR = France
DE = Germany
ES = Spain
IT = Italy
RU = Russia
JP = Japan
CN = China
IN = India
SG = Singapore
MY = Malaysia
TH = Thailand
PH = Philippines
AU = Australia
CA = Canada
MX = Mexico

(Dan 100+ negara lainnya)

Gunakan 2-letter country code!


═════════════════════════════════════════════════════════════════════════════════
API RATE LIMITS
═════════════════════════════════════════════════════════════════════════════════

Spotify:
├─ Rate limit: Generous (3600+ calls/hour)
├─ Preview: 30 seconds MP3
└─ Best for: Trending music, popular charts

YouTube:
├─ Rate limit: 10,000 units/day (free)
├─ Cost per search: 100 units
├─ Limit: ~100 searches/day free
└─ Best for: Direct music search

TikTok (RapidAPI):
├─ Rate limit: Depends on plan
├─ Free plan: Limited requests
└─ Best for: Trending sounds/challenges


═════════════════════════════════════════════════════════════════════════════════
TROUBLESHOOTING
═════════════════════════════════════════════════════════════════════════════════

❌ "Spotify credentials tidak ditemukan"
   ✅ Add SPOTIFY_CLIENT_ID & SPOTIFY_CLIENT_SECRET ke .env

❌ "YouTube API error"
   ✅ Enable YouTube Data API di Google Cloud Console
   ✅ Create & copy API key
   ✅ Add YOUTUBE_API_KEY ke .env

❌ "No preview available"
   ✅ Beberapa lagu tidak punya preview
   ✅ Try search lagu lain

❌ "Rate limit exceeded"
   ✅ Tunggu beberapa menit
   ✅ Upgrade plan jika perlu

❌ "Module not found: music_api_fetcher"
   ✅ Pastikan music_api_fetcher.py ada di folder project
   ✅ Install requests: pip install requests


═════════════════════════════════════════════════════════════════════════════════
BEST PRACTICES
═════════════════════════════════════════════════════════════════════════════════

1. MUSIC SELECTION
   ✓ Spotify trending untuk popularity
   ✓ Pilih musik dengan preview available
   ✓ Duration 30 detik perfect untuk social media

2. CACHING
   ✓ Download & cache musik
   ✓ Hindari re-download yang sama
   ✓ Organize by platform/country

3. ERROR HANDLING
   ✓ Always check jika music fetched successfully
   ✓ Fallback ke local file jika API fails
   ✓ Log API errors untuk debugging

4. PERFORMANCE
   ✓ Batch fetch multiple tracks
   ✓ Cache preview URLs
   ✓ Async download untuk banyak musik

5. COPYRIGHT
   ✓ Preview hanya 30 detik (fair use)
   ✓ Untuk production content, gunakan licensed music
   ✓ Credit artist sesuai platform requirements


═════════════════════════════════════════════════════════════════════════════════
QUICK START (TL;DR)
═════════════════════════════════════════════════════════════════════════════════

1. Buka .env, tambah:
   SPOTIFY_CLIENT_ID=your_id
   SPOTIFY_CLIENT_SECRET=your_secret

2. Edit sort_video_generator.py:
   USE_TRENDING_MUSIC = True
   TRENDING_PLATFORM = "spotify"

3. Run:
   python sort_video_generator.py

Done! Musik auto-fetched dari Spotify trending! 🎉


═════════════════════════════════════════════════════════════════════════════════
NEXT STEPS
═════════════════════════════════════════════════════════════════════════════════

✓ Get Spotify credentials (5 min)
✓ Add to .env (1 min)
✓ Update sort_video_generator.py (2 min)
✓ Run & enjoy! 🎵

For more info:
├─ music_api_fetcher.py (docstrings & code)
├─ examples_usage.py (contoh integrasi)
└─ README.md (dokumentasi lengkap)

"""

print(SETUP_GUIDE)


# ═══════════════════════════════════════════════════════════════════════════════
# QUICK USAGE EXAMPLES
# ═══════════════════════════════════════════════════════════════════════════════

QUICK_EXAMPLES = """

QUICK EXAMPLES - Copy & Run!
════════════════════════════


1️⃣ LIST TRENDING MUSIC (5 sec)
───────────────────────────────

from music_api_fetcher import list_trending_music

list_trending_music('spotify', 'ID')


2️⃣ GET & DOWNLOAD TRENDING (1 min)
──────────────────────────────────

from music_api_fetcher import MusicSearchManager

manager = MusicSearchManager()
files = manager.download_trending_music('spotify', 'ID')

print("Downloaded:", files)


3️⃣ SEARCH SPECIFIC MUSIC (1 min)
─────────────────────────────────

from music_api_fetcher import MusicSearchManager

manager = MusicSearchManager()
results = manager.search_music('Billie Eilish')

for track in results[:5]:
    print(f"{track['name']} - {track['artist']}")


4️⃣ GET TRENDING FOR MULTIPLE COUNTRIES (2 min)
─────────────────────────────────────────────

from music_api_fetcher import MusicSearchManager

manager = MusicSearchManager()

for country in ['ID', 'US', 'SG']:
    tracks = manager.get_trending_for_platform('spotify', country, limit=3)
    print(f"\nTrending in {country}:")
    for track in tracks:
        print(f"  - {track['name']}")


5️⃣ AUTO-USE IN VIDEO GENERATOR (3 min)
────────────────────────────────────

# Edit sort_video_generator.py:

USE_TRENDING_MUSIC = True
TRENDING_PLATFORM = "spotify"
MUSIC_COUNTRY = "ID"

# Run:
python sort_video_generator.py

# Video akan auto-use trending musik! 🎵

"""

print(QUICK_EXAMPLES)


if __name__ == "__main__":
    print("\n✅ Setup guide siap!\n")
    print("Follow langkah-langkah di atas untuk setup API credentials.")
    print("Kemudian Anda bisa gunakan trending musik otomatis!")
