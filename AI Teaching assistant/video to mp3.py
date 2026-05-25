import os
import subprocess

files = os.listdir("videos")

for file in files:
    if file.endswith(".mp4"):

        file_name = os.path.splitext(file)[0]

        print("Processing:", file_name)

        input_path = f"videos/{file}"
        output_path = f"audio_files/{file_name}.mp3"

        subprocess.run(["ffmpeg", "-i", input_path, output_path])