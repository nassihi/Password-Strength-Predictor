
# CLIP Explorer

An interactive web application for **zero-shot image classification** using CLIP (ViT-B/32), with a visual robustness evaluation under different image transformations such as noise, blur, darkening, and rotation.

## Features

- **Zero-Shot Classification:** Classify images using custom text labels without additional model training.
- **CLIP Model:** Uses the CLIP ViT-B/32 architecture to compare image and text representations.
- **Robustness Testing:** Evaluate how image transformations affect model predictions:
  - Gaussian noise
  - Blur
  - Darkening
  - Rotation
- **Interactive Interface:** Upload images and explore predictions through a Gradio web interface.

## Screenshots

### 1. Main Interface

![CLIP Explorer Main Interface](screenshots/main-interface.png)

### 2. Zero-Shot Classification

![Zero-Shot Classification](screenshots/zero-shot.png)

### 3. Robustness Evaluation

![Robustness Evaluation](screenshots/robustness.png)

## Installation and Usage

### 1. Clone the repository

```bash
git clone https://github.com/USERNAME/CLIP-Explorer.git
cd CLIP-Explorer
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the application

```bash
python app.py
```

Open the URL displayed in the terminal (by default):

http://127.0.0.1:7860

## Limitations

- Prediction probabilities are relative to the candidate classes provided by the user.
- Robustness testing is performed on one image at a time.
- The robustness evaluation measures prediction changes under image transformations; it does not represent a dataset-level accuracy metric.

## Technologies Used

- Python
- PyTorch
- Hugging Face Transformers
- CLIP (ViT-B/32)
- Gradio
- Pillow
- NumPy

## Author

**Zineb NASSIHI**
