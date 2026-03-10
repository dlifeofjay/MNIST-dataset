```markdown
# MNIST Digit Recognition App

A simple Streamlit web application for recognizing handwritten digits from the MNIST dataset using a pre-trained Multi-Layer Perceptron (MLP) model.

---

## 📌 Description

This project provides a web-based interface to classify handwritten digits (0-9) using a trained MLP model. Users can upload an image of a digit, and the app will predict the corresponding number using PyTorch and Streamlit.

---

## 🛠️ Installation

1. **Install Python** (Recommended: Python 3.8+)
2. **Install dependencies**:
   ```bash
   pip install streamlit torch torchvision pillow numpy
   ```
3. Ensure the pre-trained model file `mnist_model.pt` is in the same directory as the script.

---

## 🚀 Usage

1. Save the code in a file named `app.py` or similar.
2. Run the Streamlit app:
   ```bash
   streamlit run app.py
   ```
3. Open the link in your browser and upload an image of a digit (grayscale, 28x28 pixels).

---

## ✅ Features

- **Pre-trained MLP Model**: Uses a 3-layer MLP with 120 hidden units.
- **Image Preprocessing**: Converts uploaded images to grayscale, resizes to 28x28, and normalizes pixel values.
- **Streamlit Interface**: Simple, interactive UI for uploading and classifying images.
- **Fast Inference**: Leverages PyTorch for efficient model execution.

---

## 📌 Example

**Input**:  
Upload an image of a handwritten digit (e.g., `5.png`).

**Output**:  
The app will display the predicted digit (e.g., `Predicted Value: 5`).

---

## 📁 File Structure

```
mnist-digit-recognizer/
│
├── app.py                # Main Streamlit application
├── model_achitecture.py  # MLP model definition
└── mnist_model.pt        # Pre-trained model weights
```

---

## 📝 Notes

- The model expects grayscale images of size 28x28 pixels. Ensure uploaded images are properly formatted.
- The `mnist_model.pt` file must be present in the working directory for the app to function.
- The code assumes the `mlp_mnist` model class is defined in `model_achitecture.py`.

--- 

Enjoy using the MNIST Digit Recognition App! 🧠🖼️  
For feedback or enhancements, feel free to contribute! 🚀
```