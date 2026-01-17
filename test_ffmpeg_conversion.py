#!/usr/bin/env python3
"""
Simple test script to verify FFmpeg HEVC conversion works
"""
import os
import subprocess
import sys

# Add the script directory to path
sys.path.insert(0, '/mnt/e/2026/Coding/Video Generator')

from sort_video_generator import convert_hevc_to_h264, get_compatible_video_path

def test_ffmpeg_available():
    """Test if FFmpeg is installed"""
    try:
        result = subprocess.run(['ffmpeg', '-version'], 
                              capture_output=True, text=True, timeout=5)
        if result.returncode == 0:
            version = result.stdout.split('\n')[0]
            print(f"✅ FFmpeg is available: {version}")
            return True
    except (FileNotFoundError, subprocess.TimeoutExpired) as e:
        print(f"❌ FFmpeg not found: {e}")
        return False

def test_video_detection():
    """Test if we can detect MOV files"""
    video_dir = "/mnt/e/2026/Iphone/01172026/iCloud Photos"
    
    if not os.path.exists(video_dir):
        print(f"❌ Video directory not found: {video_dir}")
        return False
    
    # List .MOV files
    mov_files = [f for f in os.listdir(video_dir) if f.lower().endswith('.mov')]
    
    if mov_files:
        print(f"✅ Found {len(mov_files)} MOV file(s):")
        for f in mov_files[:3]:  # Show first 3
            print(f"   - {f}")
        return mov_files[0]
    else:
        print(f"❌ No MOV files found in {video_dir}")
        return None

def test_conversion(mov_file_path):
    """Test HEVC to H.264 conversion"""
    if not os.path.exists(mov_file_path):
        print(f"❌ Video file not found: {mov_file_path}")
        return False
    
    print(f"\n🔄 Testing conversion for: {os.path.basename(mov_file_path)}")
    
    try:
        # Test the compatible path detection
        compatible_path = get_compatible_video_path(mov_file_path)
        
        if compatible_path == mov_file_path:
            print(f"⚠️  No conversion needed (original returned)")
        else:
            print(f"✅ Conversion successful!")
            print(f"   Original: {os.path.basename(mov_file_path)}")
            print(f"   Converted: {os.path.basename(compatible_path)}")
            
            # Check if file exists
            if os.path.exists(compatible_path):
                file_size_mb = os.path.getsize(compatible_path) / (1024 * 1024)
                print(f"   File size: {file_size_mb:.1f} MB")
                return True
            else:
                print(f"⚠️  Converted file doesn't exist")
                return False
    except Exception as e:
        print(f"❌ Conversion failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    print("=" * 70)
    print("  FFMPEG HEVC CONVERSION TEST")
    print("=" * 70)
    
    # Test 1: FFmpeg availability
    print("\n1️⃣  Testing FFmpeg installation...")
    if not test_ffmpeg_available():
        print("❌ FFmpeg is required! Install with: sudo apt-get install ffmpeg")
        return False
    
    # Test 2: Video detection
    print("\n2️⃣  Testing MOV file detection...")
    mov_file = test_video_detection()
    if not mov_file:
        return False
    
    # Test 3: Conversion
    print("\n3️⃣  Testing HEVC → H.264 conversion...")
    video_dir = "/mnt/e/2026/Iphone/01172026/iCloud Photos"
    full_path = os.path.join(video_dir, mov_file)
    
    if test_conversion(full_path):
        print("\n" + "=" * 70)
        print("  ✅ ALL TESTS PASSED!")
        print("  Your system is ready to process HEVC videos")
        print("=" * 70)
        return True
    else:
        print("\n" + "=" * 70)
        print("  ❌ CONVERSION TEST FAILED")
        print("=" * 70)
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
