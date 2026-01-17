"""
MUSIK API - CONTOH PENGGUNAAN LENGKAP
"""

# ═══════════════════════════════════════════════════════════════════════════════
# CONTOH 1: List Trending Musik dari Berbagai Platform
# ═══════════════════════════════════════════════════════════════════════════════

def example_1_list_trending():
    """Display trending musik dari Spotify."""
    
    print("\n" + "="*70)
    print("EXAMPLE 1: List Trending Musik")
    print("="*70)
    
    from music_api_fetcher import list_trending_music
    
    # Instagram trending Indonesia
    print("\n🎵 INSTAGRAM TRENDING - INDONESIA\n")
    list_trending_music('instagram', 'ID')


# ═══════════════════════════════════════════════════════════════════════════════
# CONTOH 2: Search Musik Spesifik
# ═══════════════════════════════════════════════════════════════════════════════

def example_2_search_music():
    """Search specific artist atau lagu."""
    
    print("\n" + "="*70)
    print("EXAMPLE 2: Search Musik Spesifik")
    print("="*70)
    
    from music_api_fetcher import MusicSearchManager
    
    manager = MusicSearchManager()
    
    # Search Alan Walker
    print("\n🔍 Searching 'Alan Walker'...\n")
    results = manager.search_music('Alan Walker', limit=5)
    
    for i, track in enumerate(results, 1):
        print(f"{i}. {track['name']}")
        print(f"   Artist: {track['artist']}")
        print(f"   Popularity: {track.get('popularity', 'N/A')}\n")


# ═══════════════════════════════════════════════════════════════════════════════
# CONTOH 3: Download Trending Music
# ═══════════════════════════════════════════════════════════════════════════════

def example_3_download_trending():
    """Download trending musik dari Spotify."""
    
    print("\n" + "="*70)
    print("EXAMPLE 3: Download Trending Music")
    print("="*70)
    
    from music_api_fetcher import MusicSearchManager
    
    manager = MusicSearchManager()
    
    # Download trending untuk Indonesia
    print("\n📥 Downloading trending Indonesia...\n")
    files = manager.download_trending_music(
        platform='spotify',
        country='ID',
        output_dir='Music/trending/'
    )
    
    print(f"\n✓ Downloaded {len(files)} files:")
    for file in files:
        print(f"  - {file}")


# ═══════════════════════════════════════════════════════════════════════════════
# CONTOH 4: Get Trending Untuk Multiple Countries
# ═══════════════════════════════════════════════════════════════════════════════

def example_4_multiple_countries():
    """Get trending untuk berbagai negara."""
    
    print("\n" + "="*70)
    print("EXAMPLE 4: Trending Multiple Countries")
    print("="*70)
    
    from music_api_fetcher import MusicSearchManager
    
    manager = MusicSearchManager()
    
    countries = ['ID', 'US', 'SG', 'BR']
    
    for country in countries:
        print(f"\n🎵 Trending in {country}:")
        print("-" * 50)
        
        tracks = manager.get_trending_for_platform('spotify', country, limit=3)
        
        for i, track in enumerate(tracks, 1):
            print(f"{i}. {track['name']}")
            print(f"   {track.get('artist', 'Unknown')} | Popularity: {track.get('popularity', 'N/A')}")


# ═══════════════════════════════════════════════════════════════════════════════
# CONTOH 5: Integration dengan Video Generator
# ═══════════════════════════════════════════════════════════════════════════════

def example_5_integration_video_generator():
    """
    Integrasi trending musik dengan main video generator.
    Musik akan di-fetch otomatis dari Spotify.
    """
    
    print("\n" + "="*70)
    print("EXAMPLE 5: Integration dengan Video Generator")
    print("="*70)
    
    print("""
CARA MENGGUNAKAN:

1. Edit sort_video_generator.py

   Find:
   ─────
   USE_TRENDING_MUSIC = False
   
   Change to:
   ──────────
   USE_TRENDING_MUSIC = True
   TRENDING_PLATFORM = "spotify"
   MUSIC_COUNTRY = "ID"


2. Jalankan:
   ──────────
   python sort_video_generator.py


3. Video akan otomatis:
   ────────────────────
   ✓ Fetch trending musik dari Spotify
   ✓ Download preview (30 sec)
   ✓ Gunakan sebagai background musik
   ✓ Create AI-edited video dengan musik


KEUNTUNGAN:
───────────
✓ Selalu gunakan trending musik
✓ Musik update otomatis
✓ Cocok untuk Instagram Reels & TikTok
✓ Tidak perlu manual download musik
    """)


# ═══════════════════════════════════════════════════════════════════════════════
# CONTOH 6: Advanced - Custom Music Selection
# ═══════════════════════════════════════════════════════════════════════════════

def example_6_custom_selection():
    """Custom musik selection berdasarkan criteria."""
    
    print("\n" + "="*70)
    print("EXAMPLE 6: Custom Music Selection")
    print("="*70)
    
    from music_api_fetcher import MusicSearchManager
    
    manager = MusicSearchManager()
    
    # Get trending
    trending = manager.get_trending_for_platform('spotify', 'ID', limit=20)
    
    # Filter by popularity
    popular = [t for t in trending if t.get('popularity', 0) > 75]
    
    print(f"\n✓ Found {len(popular)} popular tracks (>75 popularity):\n")
    
    for track in popular[:5]:
        print(f"🎵 {track['name']}")
        print(f"   {track['artist']} | Pop: {track['popularity']}\n")


# ═══════════════════════════════════════════════════════════════════════════════
# CONTOH 7: Batch Download untuk Multiple Videos
# ═══════════════════════════════════════════════════════════════════════════════

def example_7_batch_download():
    """Download banyak musik untuk batch processing videos."""
    
    print("\n" + "="*70)
    print("EXAMPLE 7: Batch Download Music")
    print("="*70)
    
    from music_api_fetcher import MusicSearchManager
    import os
    
    manager = MusicSearchManager()
    
    # Download trending dari 3 negara
    countries = ['ID', 'US', 'SG']
    all_files = []
    
    for country in countries:
        print(f"\n📥 Downloading {country}...")
        files = manager.download_trending_music(
            'spotify',
            country,
            output_dir='Music/trending/'
        )
        all_files.extend(files)
    
    print(f"\n✓ Total downloaded: {len(all_files)} files")
    print("\nDownloaded files ready for batch video processing!")


# ═══════════════════════════════════════════════════════════════════════════════
# CONTOH 8: Smart Music Selection untuk Platform
# ═══════════════════════════════════════════════════════════════════════════════

def example_8_platform_specific():
    """Select musik berdasarkan platform target."""
    
    print("\n" + "="*70)
    print("EXAMPLE 8: Platform-Specific Music Selection")
    print("="*70)
    
    from music_api_fetcher import MusicSearchManager
    
    manager = MusicSearchManager()
    
    platforms = {
        'instagram': {
            'source': 'spotify',
            'country': 'ID',
            'volume': 0.7,
            'description': 'Instagram Reels - Musik dominan'
        },
        'tiktok': {
            'source': 'tiktok',
            'country': 'US',
            'volume': 0.75,
            'description': 'TikTok - Trending sounds'
        },
        'youtube': {
            'source': 'spotify',
            'country': 'US',
            'volume': 0.6,
            'description': 'YouTube Shorts - Balance'
        }
    }
    
    print("\n" + "="*70)
    
    for platform, config in platforms.items():
        print(f"\n📱 {platform.upper()}")
        print(f"   {config['description']}")
        print(f"   Source: {config['source']}")
        print(f"   Country: {config['country']}")
        print(f"   Volume: {config['volume']}")
        
        # Get trending untuk platform
        tracks = manager.get_trending_for_platform(
            config['source'],
            config['country'],
            limit=3
        )
        
        print(f"   Top tracks:")
        for track in tracks[:3]:
            print(f"     - {track['name']} ({track.get('artist', 'N/A')})")


# ═══════════════════════════════════════════════════════════════════════════════
# CONTOH 9: Error Handling & Fallback
# ═══════════════════════════════════════════════════════════════════════════════

def example_9_error_handling():
    """Handle errors gracefully dengan fallback."""
    
    print("\n" + "="*70)
    print("EXAMPLE 9: Error Handling & Fallback")
    print("="*70)
    
    from music_api_fetcher import MusicSearchManager
    import os
    
    manager = MusicSearchManager()
    
    # Try fetch trending, fallback ke local
    print("\n🎵 Fetching trending musik...\n")
    
    try:
        tracks = manager.get_trending_for_platform('spotify', 'ID', limit=1)
        
        if tracks:
            music_path = manager.spotify.download_preview(
                tracks[0]['preview_url'],
                'Music/current.mp3'
            )
            
            if music_path and os.path.exists(music_path):
                print(f"\n✓ Success! Using: {music_path}")
            else:
                raise Exception("Download failed")
        
        else:
            raise Exception("No tracks found")
    
    except Exception as e:
        print(f"\n⚠️ Error: {e}")
        print("💾 Falling back to local music file...")
        
        # Fallback ke local file
        fallback_path = "Music/background_music.mp3"
        if os.path.exists(fallback_path):
            print(f"✓ Using: {fallback_path}")
        else:
            print("❌ Fallback file not found!")


# ═══════════════════════════════════════════════════════════════════════════════
# CONTOH 10: Caching & Performance
# ═══════════════════════════════════════════════════════════════════════════════

def example_10_caching():
    """Smart caching untuk performance."""
    
    print("\n" + "="*70)
    print("EXAMPLE 10: Smart Caching")
    print("="*70)
    
    import os
    from music_api_fetcher import MusicSearchManager
    
    manager = MusicSearchManager()
    cache_dir = 'Music/cache/'
    os.makedirs(cache_dir, exist_ok=True)
    
    print("\n💾 Smart Caching Strategy:\n")
    
    # Check jika trending already downloaded
    if os.path.exists(f"{cache_dir}trending_cache.json"):
        print("✓ Cache hit! Using cached trending...")
        # Load dari cache
    else:
        print("✗ Cache miss. Fetching from API...")
        # Fetch dari API
        tracks = manager.get_trending_for_platform('spotify', 'ID', limit=10)
        
        # Save ke cache
        import json
        with open(f"{cache_dir}trending_cache.json", 'w') as f:
            json.dump(tracks, f)
        
        print("✓ Saved to cache")
    
    print("\n💡 Benefits:")
    print("  - Faster subsequent runs")
    print("  - Reduce API calls")
    print("  - Offline capability (if cached)")


# ═══════════════════════════════════════════════════════════════════════════════
# MAIN - Run Examples
# ═══════════════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    print("""
╔════════════════════════════════════════════════════════════════════════════╗
║          MUSIK API - CONTOH PENGGUNAAN LENGKAP                           ║
║                                                                            ║
║  Uncomment contoh yang ingin dijalankan!                                  ║
╚════════════════════════════════════════════════════════════════════════════╝
    """)
    
    # Uncomment untuk jalankan contoh:
    
    # example_1_list_trending()
    # example_2_search_music()
    # example_3_download_trending()
    # example_4_multiple_countries()
    # example_5_integration_video_generator()
    # example_6_custom_selection()
    # example_7_batch_download()
    # example_8_platform_specific()
    # example_9_error_handling()
    # example_10_caching()
    
    print("\n✅ Uncomment contoh di atas untuk jalankan!")
    print("\nAtau langsung gunakan di sort_video_generator.py:")
    print("  USE_TRENDING_MUSIC = True")
