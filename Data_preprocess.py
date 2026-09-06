import numpy as np 
import pandas as pd 
import cv2
import matplotlib.pyplot as plt
import os
import mediapipe as mp 
face_cascade = cv2.CascadeClassifier('opencv\haarcascade_frontalface_default.xml')
eye_cascade = cv2.CascadeClassifier('opencv\haarcascade_eye.xml')
mp_face = mp.solutions.face_detection.FaceDetection(
    model_selection=1, min_detection_confidence=0.5
)


def get_face_with_eye_filter(img_path):
    img = cv2.imread(img_path)
    if img is None:
        return None

    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    result = mp_face.process(rgb)

    if not result.detections:
        return None

    h, w, _ = img.shape
    d = result.detections[0]
    box = d.location_data.relative_bounding_box

    x = int(box.xmin * w)
    y = int(box.ymin * h)
    bw = int(box.width * w)
    bh = int(box.height * h)

    face = img[y:y+bh, x:x+bw]
    if face.size == 0:
        return None

    gray_face = cv2.cvtColor(face, cv2.COLOR_BGR2GRAY)
    eyes = eye_cascade.detectMultiScale(gray_face, 1.1, 5)

    if len(eyes) >= 2:
        return face
    else:
        return None

def get_face_without_eye_filter(img):
    # img = cv2.imread(img_path)
    if img is None:
        return None

    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    result = mp_face.process(rgb)

    if not result.detections:
        return None

    h, w, _ = img.shape
    d = result.detections[0]
    box = d.location_data.relative_bounding_box

    x = int(box.xmin * w)
    y = int(box.ymin * h)
    bw = int(box.width * w)
    bh = int(box.height * h)

    face = img[y:y+bh, x:x+bw]

    if face.size == 0:
        return None

    return cv2.resize(face, (128,128))


def get_cropped_images(source_dir, target_dir):
    os.makedirs(target_dir, exist_ok=True)
    valid_ext = {".jpg", ".png", ".jpeg"}

    for folder in os.scandir(source_dir):
        if not folder.is_dir():
            continue

       
        if os.path.abspath(folder.path) == os.path.abspath(target_dir):
            continue

        celebrity_name = folder.name
        src_celeb_path = folder.path
        tgt_celeb_path = os.path.join(target_dir, celebrity_name)
        os.makedirs(tgt_celeb_path, exist_ok=True)

        count = len(os.listdir(tgt_celeb_path))

        for file in os.listdir(src_celeb_path):
            file_path = os.path.join(src_celeb_path, file)
            ext = os.path.splitext(file)[1].lower()

            if ext not in valid_ext:
                continue

            img = get_face_without_eye_filter(cv2.imread(file_path))
            if img is None or img.size == 0:
                continue

            h, w, _ = img.shape
            if w < 70 or h < 70:
                continue

           
            resized = cv2.resize(img, (128, 128))
            score = cv2.Laplacian(resized, cv2.CV_64F).var()
            if score < 70:
                continue

            save_path = os.path.join(tgt_celeb_path, f"{celebrity_name}_{count}.jpg")
            cv2.imwrite(save_path, img)
            count += 1

        print(f"{celebrity_name} done. Saved: {count}")


source = r"C:\Users\umesh\OneDrive\Desktop\Data_Science\Data Science Projects\Sports Celebrity Image Classification\model\Dataset_number_1\ex_dataset"
target = r"C:\Users\umesh\OneDrive\Desktop\Data_Science\Data Science Projects\Sports Celebrity Image Classification\example\cropped_images"

if __name__=="__main__":
    get_cropped_images(source, target)





