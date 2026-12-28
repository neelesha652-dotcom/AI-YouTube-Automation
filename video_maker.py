
import asyncio
import edge_tts
import os
import textwrap
from PIL import Image, ImageDraw, ImageFont
from moviepy.editor import (
    ImageClip,
    AudioFileClip,
    concatenate_videoclips
)

WIDTH = 1280
HEIGHT = 720

async def create_voice(script):
    voice = "en-US-GuyNeural"
    communicate = edge_tts.Communicate(
        script, voice
    )
    await communicate.save("voice.mp3")

def create_video():
    with open("video_script.txt", "r",
              encoding="utf-8") as file:
        script = file.read()

    asyncio.run(create_voice(script))

    audio = AudioFileClip("voice.mp3")
    sentences = [
        line.strip() for line in script.splitlines()
        if line.strip()
    ]

    clips = []
    duration = audio.duration / max(len(sentences), 1)

    for sentence in sentences:
        img = Image.new(
            "RGB", (WIDTH, HEIGHT), "#101020"
        )
        draw = ImageDraw.Draw(img)

        font = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
            42
        )

        lines = textwrap.wrap(sentence, width=38)
        y = 260

        for line in lines:
            draw.text(
                (80, y), line,
                font=font, fill="#FFD700"
            )
            y += 65

        clips.append(
            ImageClip(img).set_duration(duration)
        )

    video = concatenate_videoclips(clips)
    video = video.set_audio(audio)

    video.write_videofile(
        "AIVONEX_LABS.mp4",
        fps=24,
        codec="libx264",
        audio_codec="aac"
    )

    print("Video created successfully!")

if __name__ == "__main__":
    create_video()
