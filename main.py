
import os
import subprocess
from PIL import Image, ImageDraw, ImageFont

os.makedirs("output", exist_ok=True)
os.makedirs("slides", exist_ok=True)

W, H = 1280, 720

lessons = [
    ("HELLO LITTLE FRIENDS!", "Welcome to our happy learning world!", "#87CEEB"),
    ("ABC TIME!", "A is for Apple, B is for Ball, C is for Cat!", "#FFB6C1"),
    ("LET'S COUNT!", "1 2 3 4 5 6 7 8 9 10!", "#FFD966"),
    ("LEARN COLORS!", "Red, Blue, Yellow and Green!", "#B6E3A8"),
    ("ANIMAL FRIENDS!", "Cat, Dog, Bunny and Bear!", "#C9B6E4"),
    ("SHAPES!", "Circle, Square and Triangle!", "#FFCC99"),
    ("DANCE TIME!", "Clap your hands and dance with me!", "#A7D8DE"),
    ("BE KIND!", "Share, care and be a good friend!", "#F7C6D0"),
    ("SING WITH ME!", "La la la! Learning is fun!", "#B8C9F5"),
    ("GOODBYE FRIENDS!", "Please Like, Share and Subscribe!", "#FFE699")
]

font_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
big = ImageFont.truetype(font_path, 65)
small = ImageFont.truetype(font_path, 35)

for i, (title, subtitle, color) in enumerate(lessons):
    img = Image.new("RGB", (W, H), color)
    d = ImageDraw.Draw(img)

    d.ellipse((950, 40, 1120, 210), fill="yellow")
    d.ellipse((500, 100, 780, 380), fill="#FFDCA8")
    d.ellipse((575, 190, 605, 220), fill="black")
    d.ellipse((675, 190, 705, 220), fill="black")
    d.arc((580, 210, 700, 310), 0, 180, fill="red", width=8)

    def centered(text, y, font, fill):
        box = d.textbbox((0, 0), text, font=font)
        x = (W - (box[2] - box[0])) / 2
        d.text((x, y), text, fill=fill, font=font)

    centered(title, 420, big, "white")
    centered(subtitle, 530, small, "#333333")

    img.save(f"slides/slide{i:02d}.png")

with open("slides/list.txt", "w") as f:
    for i in range(10):
        f.write(f"file 'slide{i:02d}.png'\n")
        f.write("duration 180\n")
    f.write("file 'slide09.png'\n")

subprocess.run([
    "ffmpeg", "-y",
    "-f", "concat", "-safe", "0",
    "-i", "slides/list.txt",
    "-f", "lavfi", "-i",
    "sine=frequency=440:sample_rate=44100:duration=1800",
    "-vf", "fps=24,format=yuv420p",
    "-t", "1800",
    "-c:v", "libx264",
    "-preset", "ultrafast",
    "-c:a", "aac",
    "output/kids_video.mp4"
], check=True)

print("30-minute video completed!")
