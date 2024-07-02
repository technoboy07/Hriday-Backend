from joblib import Parallel, delayed
import joblib
import os
from scipy.stats import wasserstein_distance
from PIL import Image
import numpy as np

def ECG_model(file_path):

    # Set up the paths to the data
    healthy_path = "/home/piyush24/Desktop/Flask_App/ECG_Flask/dataset/HEXES2"
    unhealthy_path = "/home/piyush24/Desktop/Flask_App/ECG_Flask/dataset/abnormal_ECG_png"

    # Get the list of files in each folder
    healthy_files = os.listdir(healthy_path)
    unhealthy_files = os.listdir(unhealthy_path)

    # Define the training and testing sets
    train_images = []
    train_labels = []

    # Divide the images into training set
    for file in healthy_files:
        img = Image.open(os.path.join(healthy_path, file)).convert('L')
        img = np.array(img)
        train_images.append(img)
        train_labels.append(0)

    for file in unhealthy_files:
        img = Image.open(os.path.join(unhealthy_path, file)).convert('L')
        img = np.array(img)
        train_images.append(img)
        train_labels.append(1)

    # Load the model
    svm = joblib.load('/home/piyush24/Desktop/Flask_App/ECG_Flask/ECG_svm.pkl')
    print(svm)

    # Load the image to be predicted from upload folder
    img_to_predict = Image.open(file_path).convert('L')
    img_to_predict = np.array(img_to_predict)

    # Compute the Wasserstein distance between the image to be predicted and all training images
    train_distances_to_predict = []
    for train_image in train_images:
        dist = wasserstein_distance(img_to_predict.ravel(), train_image.ravel())
        train_distances_to_predict.append(dist)
        
    # Predict the label of the image
    predicted_label = svm.predict([train_distances_to_predict])[0]

    # Print the predicted label
    if predicted_label == 0:
        return "The provided ECG seems Healthy"
    else:
        return "The provided ECG seems Unhealthy"