import numpy as np 
import pandas as pd 
import os
from skimage.feature import hog
import albumentations as A
import cv2
import pywt
# base = r"C:\Users\umesh\OneDrive\Desktop\Data_Science\Data Science Projects\Sports Celebrity Image Classification\model\dataset\cropped_images"
base = r"C:\Users\umesh\OneDrive\Desktop\Data_Science\Data Science Projects\Sports Celebrity Image Classification\example\cropped_images"

transform = A.Compose([
    A.HorizontalFlip(p=0.8),                      # Flip
    A.Rotate(limit=15, p=0.8),                    # Small rotation (-15 to +15)
    A.RandomBrightnessContrast(p=0.5),            # Brightness/Contrast
    A.ShiftScaleRotate(
        shift_limit=0.05,                         # small shift
        scale_limit=0.1,                          # slight scaling (±10%)
        rotate_limit=0,
        p=0.5
    )
])



def create_aug_data(path):
    celebrity_folders = os.scandir(path)
    for folder in celebrity_folders:
        folder_path = os.path.join(path,folder.name)
        files = os.listdir(folder_path)
        folder_length = len(files)
        count = folder_length + 50
        for file in files:
            file_path = os.path.join(folder_path,file)
            img = cv2.imread(file_path)
            aug = transform(image=img)["image"]
            cv2.imwrite(f"{folder_path}\{folder.name}{count}.jpg", aug)
            count+=1
            #print(f"{file_path}  Done------")
        print(f"Work Done Sir {folder.name}")
    

# Extracting Features From Images And saving to pandas dataframe

def extract_features_w2d(img, mode="haar", level=1):
    imgarray = img
    imgarray = cv2.cvtColor(imgarray, cv2.COLOR_RGB2GRAY)
    imgarray = np.float32(imgarray)
    imgarray /= 255
    coeff = pywt.wavedec2(imgarray, mode, level=level)

    coeff_h = list(coeff)
    coeff_h[0] *= 0

    imgarray_h = pywt.waverec2(coeff_h,mode)
    imgarray_h *= 255
    imgarray_h = np.uint8(imgarray_h)
    return imgarray_h


def extract_features_hog(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    features = hog(
        gray,
        pixels_per_cell=(8,8),
        cells_per_block=(2,2),
        orientations=9,
        feature_vector=True
    )
    return features


def create_data(path):
    features = []
    labels = []
    IMG_SIZE = (128,128)

    for folder in os.scandir(path):
        if not folder.is_dir():
            continue

        folder_path = folder.path
        for file in os.listdir(folder_path):
            file_path = os.path.join(folder_path, file)

            img = cv2.imread(file_path)
            if img is None:
                continue

            img = cv2.resize(img, IMG_SIZE)
            score = cv2.Laplacian(img, cv2.CV_64F).var()
            if score<90:
                continue 
            feature = extract_features_hog(img)  
            # feature = extract_features_w2d(img,'db1',5).flatten()
            features.append(feature)
            labels.append(folder.name)

        print(f"{folder.name} is done------")

    return np.array(features), labels


if __name__ == "__main__":
    #create_aug_data(base)
    features, labels = create_data(base)
    data = pd.DataFrame(features)
    data["celebrity_name"] = labels
    data.to_csv("celebrity_data_new.csv", index=False)
    print("dataset created successfully")
