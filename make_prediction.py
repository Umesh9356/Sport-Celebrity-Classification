import joblib
from sklearn.preprocessing import LabelEncoder
from Data_preprocess import get_face_without_eye_filter
from Creating_dataset import extract_features_hog
import cv2

def predict(img):
    model = joblib.load("first_model.joblib")
    label_encoder = joblib.load("label_encoder.joblib")
    img = get_face_without_eye_filter(img)
    img = cv2.resize(img,(128,128))
    data = extract_features_hog(img)
    data = data.reshape(1,-1)
    prediction = model.predict(data)
    return label_encoder.inverse_transform(prediction)

if __name__=="__main__":
    pass
