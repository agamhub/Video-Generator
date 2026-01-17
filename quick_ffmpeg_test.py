#!/usr/bin/env python3
"""Quick test for FFmpeg and codec detection"""
import subprocess
import sys

print("=" * 70)
print("  QUICK FFMPEG TEST")
print("=" * 70)

# Test 1: ffmpeg
print("\n1. Checking ffmpeg...")
try:
    result = subprocess.run(['ffmpeg', '-version'], capture_output=True, text=True, timeout=5)
    if result.returncode == 0:
        version = result.stdout.split('\n')[0]
        print(f"  ✅ {version}")
    else:
        print(f"  ❌ FFmpeg error")
        sys.exit(1)
except Exception as e:
    print(f"  ❌ FFmpeg not found: {e}")
    sys.exit(1)

# Test 2: ffprobe
print("\n2. Checking ffprobe...")
try:
    result = subprocess.run(['ffprobe', '-version'], capture_output=True, text=True, timeout=5)
    if result.returncode == 0:
        version = result.stdout.split('\n')[0]
        print(f"  ✅ {version}")
    else:
        print(f"  ❌ ffprobe error")
        sys.exit(1)
except Exception as e:
    print(f"  ❌ ffprobe not found: {e}")
    sys.exit(1)

print("\n" + "=" * 70)
print("  ✅ ALL FFMPEG TOOLS AVAILABLE")
print("=" * 70)
