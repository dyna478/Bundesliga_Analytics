from utils.video_utils import read_video, save_video
from trackers import Tracker
import cv2


def main(): 
    print("hello world")
    video_frames = read_video("input_videos/08fd33_4.mp4")
    save_video(video_frames, "output_videos/output_video.avi")
    tracker = Tracker('models/best.pt')
    tracks = tracker.get_object_tracks(video_frames, read_from_stub=True, stub_path="stubs/tracks_stub.pkl")

    output_video_frames = tracker.draw_annotations(video_frames, tracks,team_ball_control)
    for player in tracks['players'][0].items : 
        bbox = player 
        frame = video_frames[0]
        cropped_image = frame[bbox[1]:bbox[3], bbox[0]:bbox[2]]
        cv2.imwrite(f"output_videos/cropped_image.jpg", cropped_image)

    player_assigner = PlayerBallAssigner()
    team_ball_control = []

    for frame_num, player_track in enumerate(tracks['player']):
        ball_bbox = tracks['ball'][frame_num][1]['bbox']
        assigned_player = player_assigner.assign_ball_to_players(player_track, ball_bbox)
        if assigned_player != -1:
            tracks['player'][frame_num][1]['has_ball'] = True 
            team_ball_control.append(tracks['player'][frame_num][assigned_player]['team'])
        else:
            team_ball_control.append(team_ball_control[-1])


if __name__ == '__main__' : 
    main()
