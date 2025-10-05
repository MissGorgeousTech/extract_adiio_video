#!/usr/bin/env python3
"""
Video to Audio Extractor for Adobe Podcast
Extracts audio from video files and saves as high-quality WAV or MP3
"""

import os
import sys
from pathlib import Path

try:
    from moviepy.editor import VideoFileClip
except ImportError:
    print("Error: moviepy not installed")
    print("Install with: pip install moviepy")
    sys.exit(1)


def extract_audio(video_path, output_format='wav', output_path=None):
    """
    Extract audio from video file
    
    Args:
        video_path: Path to input video file
        output_format: 'wav' or 'mp3' (default: wav for best quality)
        output_path: Optional custom output path
    
    Returns:
        Path to extracted audio file
    """
    video_path = Path(video_path)
    
    if not video_path.exists():
        raise FileNotFoundError(f"Video file not found: {video_path}")
    
    # Generate output filename
    if output_path is None:
        output_path = video_path.with_suffix(f'.{output_format}')
    else:
        output_path = Path(output_path)
    
    print(f"Extracting audio from: {video_path.name}")
    print(f"Output file: {output_path.name}")
    
    try:
        # Load video and extract audio
        video = VideoFileClip(str(video_path))
        audio = video.audio
        
        if audio is None:
            raise ValueError("No audio track found in video file")
        
        # Write audio file
        if output_format == 'wav':
            audio.write_audiofile(
                str(output_path),
                codec='pcm_s16le',  # High quality WAV
                fps=44100,  # Standard sample rate
                nbytes=2,
                bitrate=None
            )
        elif output_format == 'mp3':
            audio.write_audiofile(
                str(output_path),
                codec='libmp3lame',
                bitrate='320k',  # High quality MP3
                fps=44100
            )
        else:
            raise ValueError(f"Unsupported format: {output_format}")
        
        # Clean up
        audio.close()
        video.close()
        
        print(f"\n✓ Audio extracted successfully!")
        print(f"File size: {output_path.stat().st_size / (1024*1024):.2f} MB")
        return output_path
        
    except Exception as e:
        print(f"\n✗ Error extracting audio: {e}")
        raise


def main():
    if len(sys.argv) < 2:
        print("Usage: python extract_audio.py <video_file> [output_format]")
        print("Example: python extract_audio.py presentation.mp4 wav")
        print("Formats: wav (recommended), mp3")
        sys.exit(1)
    
    video_file = sys.argv[1]
    output_format = sys.argv[2] if len(sys.argv) > 2 else 'wav'
    
    try:
        extract_audio(video_file, output_format)
    except Exception as e:
        sys.exit(1)


if __name__ == "__main__":
    main()