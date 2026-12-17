# رسائل من الغيم — Anime Studio

30-second original anime-inspired animatic. Output: 1280x720 H.264 MP4.

## Story
A young traveler discovers a mysterious compass that reveals a path to a lighthouse floating above the clouds.

## Pipeline
Python + Pillow procedural artwork, recurring character design, atmospheric motion, FFmpeg video/audio assembly, GitHub Actions Ubuntu CPU runner.

## Run locally
Install Python 3.11+, FFmpeg and Pillow, then run:

    python -m pip install Pillow
    python tools/render_episode.py

Outputs: output/storyboard.jpg, output/episode-01-720p.mp4 and output/ambient.wav.

## GitHub Actions
Open Actions, select Anime Studio - Render Episode 01, then Run workflow. Download the anime-episode-01-720p artifact.

## Current stage
This is a procedural animatic proof of concept, not yet full AI-generated character animation. Future iterations can replace scene layers with AI-generated keyframes and add voice acting.