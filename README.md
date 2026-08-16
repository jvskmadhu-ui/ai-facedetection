# AI Face Detection

This project implements a real-time face detection application using a webcam. It utilizes OpenCV's Haar Cascade classifier to detect faces in video frames.

## Project Structure

```
ai-face-detection
├── src
│   ├── __init__.py
│   └── face_detection.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Requirements

To run this project, you need to install the following dependencies:

- `opencv-python`

You can install the required packages using pip:

```
pip install -r requirements.txt
```

## Usage

1. Ensure your webcam is connected and accessible.
2. Run the face detection application:

```
python src/face_detection.py
```

3. The application will open a window displaying the webcam feed with detected faces highlighted. Press 'Q' to exit the application.

## Notes

- Make sure to grant camera access if prompted.
- Adjust the parameters in `face_detection.py` for different detection sensitivity and performance.