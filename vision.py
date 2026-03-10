from model_achitecture import mlp_mnist
import torch
import torch.nn as nn
import cv2 as cv
import numpy as np
from torchvision.transforms import v2 as T
import streamlit as st
from PIL import Image

#Model achitecture connect

model = mlp_mnist(28 * 28, 10, 120)
loaded_weights = torch.load("mnist_model.pt", weights_only=True)
model.load_state_dict(loaded_weights)
model.eval()

transform = T.Compose([
    T.ToImage(),
    T.Grayscale(num_output_channels=1),
    T.Resize((28, 28)),
    T.ToDtype(torch.float32, scale=True)
])

#vision initialization
st.header("Mnist Digit Recognision")
st.write("Please upload an image of the digit for the model to classify")


file = st.file_uploader("Upload a picture")

if file is not None:
    img = Image.open(file)

    image = transform(img)

    tensor = image.view(1, -1)
    with torch.no_grad():
        output = model(tensor)
        pred = torch.argmax(output, dim=1).item()

    st.write(f"Predicted Value:", pred)