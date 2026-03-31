# Stereo Depth Estimation using Flask (API + CLI)

## Overview

This project implements **stereo depth estimation** using classical computer vision techniques. It takes a pair of stereo images (left and right) and generates a **depth (disparity) map** showing how far objects are from the camera.

The system supports both:

* **CLI Mode** – Run from the terminal
* **API Mode** – Access through a Flask REST API

This project demonstrates key concepts in **computer vision** using the OpenCV library and a lightweight web server built with Flask.

---

## Features

* Stereo depth estimation using **StereoSGBM algorithm**
* Works as both **CLI tool and REST API**
* Depth visualization using **color mapping**
* Noise reduction using **bilateral filtering**
* Structured and modular project architecture
* Logging system for debugging and monitoring

---

## Project Structure

```
Stereo-Depth-estimation/
│
├── app.py
├── config.py
├── requirements.txt
├── README.md
│
├── depth/
│   ├── __init__.py
│   └── stereo.py
│
├── routes/
│   └── depth_routes.py
│
├── utils/
│   ├── __init__.py
│   └── logger.py
│
├── static/
│   └── outputs/
│
├── uploads/
│
└── logs/
```

---

## Installation

Clone the repository:

```
git clone https://github.com/your-username/stereo-depth-estimation.git
```

Navigate into the project folder:

```
cd stereo-depth-estimation
```

Install required dependencies:

```
pip install -r requirements.txt
```

---

## Running the Project

### Run API Mode

```
python app.py --mode api
```

Server starts at:

```
http://127.0.0.1:5000
```

---

### Run CLI Mode

Place stereo images in the project folder:

```
left.png
right.png
```

Then run:

```
python app.py --mode cli --left left.png --right right.png
```

The generated depth map will be saved in:

```
static/outputs/depth.png
```

---

## API Usage

### Endpoint

```
POST /depth
```

### Request (Form Data)

| Key   | Type | Description        |
| ----- | ---- | ------------------ |
| left  | File | Left stereo image  |
| right | File | Right stereo image |

### Example Request

```
curl -X POST http://127.0.0.1:5000/depth \
-F "left=@left.png" \
-F "right=@right.png"
```

### Example Response

```json
{
  "status": "success",
  "output": "static/outputs/depth.png"
}
```

---

## How It Works

1. Load stereo images
2. Convert to grayscale
3. Apply histogram equalization
4. Compute disparity using StereoSGBM
5. Normalize disparity values
6. Apply color map for visualization
7. Save the generated depth map

---

## Sample Output

The output is a **colored depth map** where:

* **Blue** → Far objects
* **Green** → Medium distance
* **Red / Yellow** → Near objects

Example:

```
static/outputs/depth.png
```

---

## Tech Stack

* Python
* OpenCV
* Flask
* NumPy

---

## Limitations

* Requires **rectified stereo images**
* Sensitive to camera alignment
* Performs poorly on **textureless surfaces**
* Not suitable for arbitrary phone images

---

## Future Improvements

Possible enhancements include:

* Web interface for image upload
* Real-time depth estimation using webcams
* Deep learning based depth estimation
* Docker support for easier deployment

---

## Author

Developed as a **Computer Vision project** demonstrating stereo vision and depth perception using classical algorithms.

---
