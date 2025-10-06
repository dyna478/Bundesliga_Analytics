from ultralytics import YOLO 

model = YOLO('model/best.pt')
results = model.predict('input_videos/08fd33_4.mp4', save = True)
print(results[0])

print('==================================')

for box in results[0].boxes:
    print(box)

def save_video(output_video_frames, output_video_path):
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    fps = 30
    height, width, _ = output_video_frames[0].shape
    out = cv2.VideoWriter(output_video_path, fourcc, fps, (width, height))
    for frame in output_video_frames:
        out.write(frame)
    out.release