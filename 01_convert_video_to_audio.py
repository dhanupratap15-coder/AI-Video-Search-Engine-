import os
import subprocess
files = os.listdir("Video")
print(files)
for file in files :
    subprocess.run(["ffmpeg", "-i", f"Video/{file}", f"Audio/{file}.mp3"])
    print(f"{file}Converted")