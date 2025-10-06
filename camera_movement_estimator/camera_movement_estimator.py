import pickle
import cv2
import numpy as np
import sys
sys.path.append('../')
from utils import measure_distance  , measure_xy_distance


class CameraMovementEstimator:
    

    

    def __init__(self,frame):
        self.minimum_distance = 5

        self.lk_params = dict(
            winSize = (15,15),
            maxLevel = 2,
            criteria = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT,10,0.03)
        )

        first_frame_grayscale = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
        mask_features = np.zeros_like(first_frame_grayscale)
        mask_features[:,0:20] = 1
        mask_features[:,900:1050] = 1

        self.features = dict(
            maxCorners = 100,
            qualityLevel = 0.3,
            minDistance =3,
            blockSize = 7,
            mask = mask_features
        )

    def get_camera_movement(self, frames, read_from_stub = False, stub_path = None):
        if read_from_stub and stub_path:
            with open(stub_path, 'rb') as f:
                camera_movement = pickle.load(f)
            return camera_movement

        # Estimate camera movement using optical flow or other methods
        camera_movement = [[0,0]]*len(frames)
        old_gray = cv2.cvtColor(frames[0], cv2.COLOR_BGR2GRAY)
        old_features = cv2.goodFeaturesToTrack(old_gray, **self.features)
        for frame_num in range(1, len(frames)):
            new_gray = cv2.cvtColor(frames[frame_num], cv2.COLOR_BGR2GRAY)
            new_features, _, _ = cv2.calcOpticalFlowPyrLK(old_gray, new_gray, old_features, None, **self.lk_params)
            max_distance = 0 
            camera_mouvement_x , camera_movement_y = 0,0
            for i, (new, old) in enumerate(zip(new_features, old_features)):
                new_features_point = new_ravel()
                old_features_point = old.ravel()

            old_gray = new_gray
            old_features = new_features
            distance = measure_distance(new_features_point, old_features_point)
            if distance > max_distance : 
                max_distance = distance
                camera_mouvement_x = new_features_point[0] - old_features_point[0]
                camera_movement_y = new_features_point[1] - old_features_point[1]    
        if max_distance > self.minimum_distance :
            camera_movement[frame_num] = [camera_mouvement_x, camera_movement_y]
            old_features = cv2.goodFeaturesToTrack(frame_gray, **self.features)
        
        old_gray = frame_gray.copy()
        return camera_movement
