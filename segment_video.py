import os, cv2
from tqdm import tqdm

video_path = "input_video.mp4"
output_dir = "segments"
os.makedirs(output_dir, exist_ok=True)

cap = cv2.VideoCapture(video_path)
fps = int(cap.get(cv2.CAP_PROP_FPS))
total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
duration = int(total_frames / fps)

print(f"Segmenting '{video_path}' at 1-second intervals ({duration}s total)")
for t in tqdm(range(duration)):
    cap.set(cv2.CAP_PROP_POS_FRAMES, t * fps)
    out = cv2.VideoWriter(
        f"{output_dir}/segment_{t:04d}.mp4",
        cv2.VideoWriter_fourcc(*"mp4v"),
        fps,
        (int(cap.get(3)), int(cap.get(4))),
    )
    for _ in range(fps):
        ret, frame = cap.read()
        if not ret:
            break
        out.write(frame)
    out.release()

cap.release()
print(f"Segments saved in '{output_dir}'")
