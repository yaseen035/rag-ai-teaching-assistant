import os
import subprocess

lst = os.listdir("scholarships_videos")
for i in lst:
    file_name = i.split("(144")[0]
    subprocess.run(["ffmpeg", "-i", f"scholarships_videos/{i}", f"scholarships_audios/{file_name}.mp3"])