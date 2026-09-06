# from retinaface import RetinaFace
# import cv2

# img_path = "dataset\Rohit_Sharma\OIF (3).jpg"
# img = cv2.imread(img_path)

# faces = RetinaFace.detect_faces(img_path)

# if isinstance(faces, dict):
#     for key in faces:

#         x1, y1, x2, y2 = faces[key]["facial_area"]
#         face = img[y1:y2, x1:x2]
#         cv2.imshow("Face", face)
#         cv2.waitKey(0)

import cv2
import mediapipe as mp

mp_face = mp.solutions.face_detection.FaceDetection(
    model_selection=1, min_detection_confidence=0.5
)

def get_face_fast(img_path):
    img = cv2.imread(img_path)
    if img is None:
        return None

    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    result = mp_face.process(rgb)

    if not result.detections:
        return None

    h, w, _ = img.shape
    d = result.detections[0]   # first face
    box = d.location_data.relative_bounding_box

    x = int(box.xmin * w)
    y = int(box.ymin * h)
    bw = int(box.width * w)
    bh = int(box.height * h)

    face = img[y:y+bh, x:x+bw]
    return face

result = get_face_fast('dataset\Rohit_Sharma\OIF (3).jpg')
cv2.imshow("image",result)
cv2.waitKey(0)