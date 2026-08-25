# Automatic Number Plate Detection

https://anpr-9s41.onrender.com/

VisionX is a web-based object detection application built with FastAPI. It allows users to perform object detection either by uploading an image or using a live webcam. The application communicates with a deployed machine-learning inference API and provides configurable inference parameters such as confidence threshold, IoU threshold, and image size.

Features
Image Upload Detection
Upload JPG, JPEG, PNG, or WebP images.
Preview the selected image before inference.
Send the image to the deployed object-detection API.

Live Webcam Detection
Access the user's webcam directly from the browser.
Capture a webcam frame.
Send the captured frame for object detection.

Configurable Inference
Confidence threshold (conf)
IoU threshold (iou)
Image size (imgsz)

FastAPI Backend
Handles image uploads.
Forwards requests to the deployed ML inference service.
Returns prediction results as JSON.

