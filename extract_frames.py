import os, subprocess

video_dir = "segments"
frame_dir = "frames"
os.makedirs(frame_dir, exist_ok=True)

for f in sorted(os.listdir(video_dir)):
    name = os.path.splitext(f)[0]
    input_path = os.path.join(video_dir, f)
    output_path = os.path.join(frame_dir, f"{name}_%04d.jpg")
    subprocess.run(["ffmpeg", "-i", input_path, "-vf", "fps=1", output_path])

print("Extracted 1-Hz frames from all 1-s segments into 'frames/'")
