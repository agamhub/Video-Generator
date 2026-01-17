"""
Music API Fetcher - Integrasi dengan musik trending dari berbagai platform
Support: Spotify, YouTube Music, TikTok Trending, Instagram Popular
"""

import os
import requests
import json
from typing import List, Dict, Optional
import urllib.parse
from pathlib import Path


class SpotifyMusicFetcher:
    """
    Fetch trending & popular musik dari Spotify.
    Cocok untuk Instagram Reels & TikTok.
    """
    
    def __init__(self, client_id: str = None, client_secret: str = None):
        """
        Initialize Spotify fetcher.
        
        Args:
            client_id: Spotify API Client ID
            client_secret: Spotify API Client Secret
            
        Setup:
            1. Go to: https://developer.spotify.com/dashboard
            2. Create app
            3. Get Client ID & Secret
            4. Set di .env: SPOTIFY_CLIENT_ID, SPOTIFY_CLIENT_SECRET
        """
        self.client_id = client_id or os.getenv("SPOTIFY_CLIENT_ID")
        self.client_secret = client_secret or os.getenv("SPOTIFY_CLIENT_SECRET")
        self.access_token = None
        self.base_url = "https://api.spotify.com/v1"
        
        if self.client_id and self.client_secret:
            self._authenticate()
        else:
            print("⚠️ Spotify credentials tidak ditemukan")
            print("   Set SPOTIFY_CLIENT_ID & SPOTIFY_CLIENT_SECRET di .env")
    
    def _authenticate(self):
        """Get access token dari Spotify."""
        auth_url = "https://accounts.spotify.com/api/token"
        
        payload = {
            'grant_type': 'client_credentials',
            'client_id': self.client_id,
            'client_secret': self.client_secret,
        }
        
        try:
            response = requests.post(auth_url, data=payload)
            response.raise_for_status()
            self.access_token = response.json()['access_token']
            print("✓ Spotify authenticated successfully")
        except Exception as e:
            print(f"❌ Spotify authentication failed: {e}")
    
    def get_headers(self):
        """Get authorization headers."""
        return {
            'Authorization': f'Bearer {self.access_token}'
        }
    
    def get_trending_tracks(self, country: str = "ID", limit: int = 10) -> List[Dict]:
        """
        Get trending tracks dari Spotify Viral chart.
        
        Args:
            country: Country code (ID, US, SG, MY, PH, dll)
            limit: Jumlah track (1-50)
        
        Returns:
            List of track info dengan URL preview
        
        Example:
            >>> fetcher = SpotifyMusicFetcher()
            >>> tracks = fetcher.get_trending_tracks(country="ID", limit=5)
            >>> for track in tracks:
            >>>     print(f"{track['name']} - {track['artist']}")
        """
        if not self.access_token:
            print("❌ Not authenticated with Spotify")
            return []
        
        try:
            # Spotify Viral chart playlist untuk berbagai negara
            viral_playlists = {
                'ID': '37i9dQZEVXbobapsDM69uP',  # Viral 50 Indonesia
                'US': '37i9dQZEVXbLRQcFuL9XwO',  # Viral 50 USA
                'BR': '37i9dQZEVXbMDoHDSXo6UC',  # Viral 50 Brazil
                'IN': '37i9dQZEVXbLZ52XmnySJg',  # Viral 50 India
                'SG': '37i9dQZEVXbLnolsZ8JaFM',  # Viral 50 Singapore
                'GB': '37i9dQZEVXbLnolsZ8JaFM',  # Viral 50 UK
            }
            
            playlist_id = viral_playlists.get(country, viral_playlists['US'])
            
            url = f"{self.base_url}/playlists/{playlist_id}/tracks"
            params = {'limit': min(limit, 50)}
            
            response = requests.get(url, headers=self.get_headers(), params=params)
            response.raise_for_status()
            
            tracks = []
            for item in response.json()['items']:
                track = item['track']
                if track and track.get('preview_url'):  # Only if preview available
                    tracks.append({
                        'name': track['name'],
                        'artist': ', '.join([a['name'] for a in track['artists']]),
                        'preview_url': track['preview_url'],
                        'spotify_url': track['external_urls']['spotify'],
                        'duration_ms': track['duration_ms'],
                        'popularity': track['popularity'],
                        'album': track['album']['name'],
                        'image_url': track['album']['images'][0]['url'] if track['album']['images'] else None
                    })
            
            print(f"✓ Found {len(tracks)} trending tracks from Spotify")
            return tracks
            
        except Exception as e:
            print(f"❌ Error fetching trending tracks: {e}")
            return []
    
    def get_top_tracks(self, country: str = "ID", limit: int = 10) -> List[Dict]:
        """
        Get top 50 tracks dari Spotify untuk negara tertentu.
        
        Args:
            country: Country code
            limit: Jumlah track
        
        Returns:
            List of top tracks
        """
        if not self.access_token:
            return []
        
        try:
            top_playlists = {
                'ID': '37i9dQZEVXbP5HBvQc7A2D',  # Top 50 Indonesia
                'US': '37i9dQZEVXbLp5XoPON0wI',  # Top 50 USA
                'BR': '37i9dQZEVXbMg23U1CFiJ4',  # Top 50 Brazil
                'SG': '37i9dQZEVXbLMTnDCCeGrN',  # Top 50 Singapore
            }
            
            playlist_id = top_playlists.get(country, top_playlists['US'])
            
            url = f"{self.base_url}/playlists/{playlist_id}/tracks"
            params = {'limit': min(limit, 50)}
            
            response = requests.get(url, headers=self.get_headers(), params=params)
            response.raise_for_status()
            
            tracks = []
            for item in response.json()['items']:
                track = item['track']
                if track and track.get('preview_url'):
                    tracks.append({
                        'name': track['name'],
                        'artist': ', '.join([a['name'] for a in track['artists']]),
                        'preview_url': track['preview_url'],
                        'duration_ms': track['duration_ms'],
                        'popularity': track['popularity'],
                    })
            
            return tracks
            
        except Exception as e:
            print(f"❌ Error: {e}")
            return []
    
    def search_music(self, query: str, limit: int = 10) -> List[Dict]:
        """
        Search musik berdasarkan keyword.
        
        Args:
            query: Search query (artist, song name, dll)
            limit: Jumlah hasil
        
        Returns:
            List of matching tracks
        
        Example:
            >>> tracks = fetcher.search_music("Alan Walker")
            >>> tracks = fetcher.search_music("Alone")
        """
        if not self.access_token:
            return []
        
        try:
            url = f"{self.base_url}/search"
            params = {
                'q': query,
                'type': 'track',
                'limit': min(limit, 50)
            }
            
            response = requests.get(url, headers=self.get_headers(), params=params)
            response.raise_for_status()
            
            tracks = []
            for track in response.json()['tracks']['items']:
                if track.get('preview_url'):
                    tracks.append({
                        'name': track['name'],
                        'artist': ', '.join([a['name'] for a in track['artists']]),
                        'preview_url': track['preview_url'],
                        'duration_ms': track['duration_ms'],
                        'popularity': track['popularity'],
                    })
            
            return tracks
            
        except Exception as e:
            print(f"❌ Search error: {e}")
            return []
    
    def download_preview(self, preview_url: str, output_path: str) -> bool:
        """
        Download music preview dari Spotify.
        
        Args:
            preview_url: Preview URL dari Spotify
            output_path: Path untuk save file
        
        Returns:
            True jika berhasil
        
        Note:
            Preview hanya 30 detik, perfect untuk social media!
        """
        try:
            print(f"🎵 Downloading music preview...")
            response = requests.get(preview_url, stream=True)
            response.raise_for_status()
            
            # Ensure output directory exists
            Path(output_path).parent.mkdir(parents=True, exist_ok=True)
            
            with open(output_path, 'wb') as f:
                f.write(response.content)
            
            file_size_mb = os.path.getsize(output_path) / (1024 * 1024)
            print(f"✓ Downloaded: {output_path} ({file_size_mb:.2f} MB)")
            return True
            
        except Exception as e:
            print(f"❌ Download error: {e}")
            return False


class TikTokTrendingFetcher:
    """
    Fetch trending musik dari TikTok.
    Uses JSearch API (unofficial but reliable).
    """
    
    def __init__(self):
        """Initialize TikTok fetcher."""
        self.base_url = "https://api.tiktok.com/v1"
        print("⚠️ Note: TikTok official API requires business account")
        print("   Using alternative: RapidAPI TikTok endpoint")
    
    def get_trending_sounds(self, limit: int = 10) -> List[Dict]:
        """
        Get trending sounds dari TikTok.
        Requires RapidAPI subscription.
        
        Cara setup:
        1. Go to: https://rapidapi.com/tstewart161/api/tiktok-api
        2. Subscribe to free plan
        3. Get API key
        4. Set di .env: RAPIDAPI_KEY
        
        Args:
            limit: Jumlah trending sound
        
        Returns:
            List of trending sounds
        """
        api_key = os.getenv("RAPIDAPI_KEY")
        
        if not api_key:
            print("⚠️ RAPIDAPI_KEY tidak ditemukan di .env")
            print("   Subscribe di: https://rapidapi.com/tstewart161/api/tiktok-api")
            return []
        
        try:
            url = "https://tiktok-api.p.rapidapi.com/feed/trending"
            headers = {
                "X-RapidAPI-Key": api_key,
                "X-RapidAPI-Host": "tiktok-api.p.rapidapi.com"
            }
            
            response = requests.get(url, headers=headers)
            response.raise_for_status()
            
            # Process response (structure depends on API)
            print("✓ Fetched trending sounds from TikTok")
            return response.json()
            
        except Exception as e:
            print(f"❌ TikTok fetch error: {e}")
            return []


class InstagramMusicFetcher:
    """
    Fetch trending musik dari Instagram Music Library.
    Instagram menggunakan musik dari berbagai sumber.
    """
    
    @staticmethod
    def get_popular_music_suggestions() -> List[Dict]:
        """
        Get popular music suggestions untuk Instagram Reels.
        Based on Spotify trending + community popularity.
        
        Returns:
            List of popular music untuk Instagram
        """
        suggestions = [
            {
                'genre': 'Pop',
                'description': 'Trending pop untuk Instagram Reels',
                'search_terms': ['Post Malone', 'The Weeknd', 'Ariana Grande', 'Billie Eilish']
            },
            {
                'genre': 'EDM',
                'description': 'Electronic dance music viral',
                'search_terms': ['Alan Walker', 'David Guetta', 'Calvin Harris', 'Marshmello']
            },
            {
                'genre': 'Hip Hop',
                'description': 'Trending hip hop & rap',
                'search_terms': ['Travis Scott', 'Drake', 'The Weeknd', 'Kendrick Lamar']
            },
            {
                'genre': 'Indie/Alternative',
                'description': 'Indie trending songs',
                'search_terms': ['Conan Gray', 'Cavetown', 'Girl in Red', 'beabadoobee']
            },
            {
                'genre': 'Lofi',
                'description': 'Lofi beats untuk content creation',
                'search_terms': ['Chill Beats', 'Study Music', 'Ambient', 'Lo-fi Hip Hop']
            }
        ]
        return suggestions


class YouTubeMusicSearcher:
    """
    Search & fetch musik dari YouTube.
    Menggunakan youtube-search-python atau google-api.
    """
    
    def __init__(self, youtube_api_key: str = None):
        """
        Initialize YouTube Music searcher.
        
        Args:
            youtube_api_key: YouTube Data API key
        """
        self.api_key = youtube_api_key or os.getenv("YOUTUBE_API_KEY")
        self.base_url = "https://www.googleapis.com/youtube/v3"
    
    def search_music(self, query: str, limit: int = 10) -> List[Dict]:
        """
        Search music di YouTube.
        
        Args:
            query: Search query
            limit: Jumlah hasil
        
        Returns:
            List of search results dengan video URL
        """
        if not self.api_key:
            print("⚠️ YOUTUBE_API_KEY tidak ditemukan")
            return []
        
        try:
            url = f"{self.base_url}/search"
            params = {
                'q': query,
                'key': self.api_key,
                'type': 'video',
                'part': 'snippet',
                'maxResults': limit,
                'videoCategoryId': '10'  # Music category
            }
            
            response = requests.get(url, params=params)
            response.raise_for_status()
            
            results = []
            for item in response.json()['items']:
                results.append({
                    'title': item['snippet']['title'],
                    'channel': item['snippet']['channelTitle'],
                    'video_id': item['id']['videoId'],
                    'youtube_url': f"https://www.youtube.com/watch?v={item['id']['videoId']}",
                    'thumbnail': item['snippet']['thumbnails']['default']['url']
                })
            
            return results
            
        except Exception as e:
            print(f"❌ YouTube search error: {e}")
            return []


class MusicSearchManager:
    """
    Manager untuk berbagai music search APIs.
    Auto-select best available API.
    """
    
    def __init__(self):
        """Initialize music search manager."""
        self.spotify = SpotifyMusicFetcher()
        self.tiktok = TikTokTrendingFetcher()
        self.instagram = InstagramMusicFetcher()
        self.youtube = YouTubeMusicSearcher()
        
        print("✓ Music Search Manager initialized")
    
    def get_trending_for_platform(self, platform: str = "instagram", 
                                   country: str = "ID", limit: int = 10) -> List[Dict]:
        """
        Get trending music untuk platform tertentu.
        
        Args:
            platform: 'instagram', 'tiktok', 'youtube', 'spotify'
            country: Country code
            limit: Jumlah hasil
        
        Returns:
            List of trending tracks dengan preview URL
        
        Example:
            >>> manager = MusicSearchManager()
            >>> tracks = manager.get_trending_for_platform('instagram')
            >>> for track in tracks:
            >>>     print(f"{track['name']} - {track['artist']}")
        """
        if platform.lower() == 'spotify' or platform.lower() == 'instagram':
            print(f"\n🎵 Fetching trending music for {platform}...")
            return self.spotify.get_trending_tracks(country, limit)
        
        elif platform.lower() == 'tiktok':
            print(f"\n🎵 Fetching trending sounds for TikTok...")
            return self.tiktok.get_trending_sounds(limit)
        
        elif platform.lower() == 'youtube':
            print(f"\n🎵 Searching popular music on YouTube...")
            return self.youtube.search_music("trending music", limit)
        
        else:
            print(f"❌ Unknown platform: {platform}")
            return []
    
    def search_music(self, query: str, platform: str = "spotify", limit: int = 10) -> List[Dict]:
        """
        Search musik dengan keyword.
        
        Args:
            query: Search term
            platform: Prioritize search platform
            limit: Jumlah hasil
        
        Returns:
            List of search results
        
        Example:
            >>> results = manager.search_music("Alan Walker")
            >>> results = manager.search_music("Billie Eilish - Blinding Lights")
        """
        print(f"\n🔍 Searching '{query}' on {platform}...")
        
        if platform.lower() == 'spotify':
            return self.spotify.search_music(query, limit)
        elif platform.lower() == 'youtube':
            return self.youtube.search_music(query, limit)
        else:
            # Default to Spotify
            return self.spotify.search_music(query, limit)
    
    def download_trending_music(self, platform: str = "instagram", 
                                country: str = "ID", 
                                output_dir: str = "Music/trending/") -> List[str]:
        """
        Download trending music untuk platform.
        Auto-downloads preview/full track jika tersedia.
        
        Args:
            platform: Source platform
            country: Country code
            output_dir: Directory untuk save musik
        
        Returns:
            List of downloaded file paths
        
        Example:
            >>> manager = MusicSearchManager()
            >>> files = manager.download_trending_music('instagram', 'ID')
            >>> for file in files:
            >>>     print(f"Downloaded: {file}")
        """
        tracks = self.get_trending_for_platform(platform, country, limit=5)
        
        if not tracks:
            print("❌ No tracks to download")
            return []
        
        downloaded_files = []
        
        for i, track in enumerate(tracks, 1):
            if 'preview_url' in track and track['preview_url']:
                filename = f"{output_dir}{i:02d}_{track['name'][:30]}.mp3"
                
                if self.spotify.download_preview(track['preview_url'], filename):
                    downloaded_files.append(filename)
            
            else:
                print(f"⚠️ No preview available for {track['name']}")
        
        print(f"\n✓ Downloaded {len(downloaded_files)} tracks")
        return downloaded_files


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def list_trending_music(platform: str = "instagram", country: str = "ID"):
    """
    Display trending music dengan details.
    
    Args:
        platform: 'spotify', 'instagram', 'tiktok', 'youtube'
        country: Country code (ID, US, SG, MY, PH, dll)
    
    Example:
        >>> list_trending_music('instagram', 'ID')
    """
    manager = MusicSearchManager()
    tracks = manager.get_trending_for_platform(platform, country, limit=15)
    
    if not tracks:
        print(f"❌ No trending tracks found for {platform}")
        return
    
    print(f"\n{'='*80}")
    print(f"🎵 TRENDING MUSIC ON {platform.upper()} ({country})")
    print(f"{'='*80}\n")
    
    for i, track in enumerate(tracks, 1):
        print(f"{i:2d}. {track['name']}")
        print(f"    Artist: {track.get('artist', 'N/A')}")
        print(f"    Popularity: {track.get('popularity', 'N/A')}")
        if 'preview_url' in track and track['preview_url']:
            print(f"    ✓ Preview available (30 sec)")
        print()


if __name__ == "__main__":
    # Example usage
    
    # List trending music untuk Instagram
    list_trending_music('instagram', 'ID')
    
    # Download trending music
    manager = MusicSearchManager()
    files = manager.download_trending_music('instagram', 'ID')
