# Emotion Detector Application

## Overview
This project is an AI-based web application that detects and analyzes emotions from text. It is developed as part of a final project to demonstrate software engineering practices in building and deploying AI applications. The application leverages the IBM Watson NLP library to analyze user input and identify the dominant emotion.

## Technologies Used
* **Programming Language:** Python
* **Web Framework:** Flask
* **AI/NLP Service:** IBM Watson NLP API
* **Testing & Quality:** Unittest, Pylint

## Features
* **Emotion Analysis:** Analyzes input text to extract scores for five emotions: anger, disgust, fear, joy, and sadness.
* **Dominant Emotion Extraction:** Automatically identifies and highlights the most prominent emotion from the text.
* **Web Interface:** Provides a simple and interactive web-based UI for users to input text and view analysis results.
* **Error Handling:** Gracefully handles invalid or blank inputs, returning user-friendly error messages (Status Code 400 management).

## Project Structure
* `EmotionDetection/`: A Python package containing the core logic for API requests and response formatting.
* `server.py`: The Flask application script that handles web routing and deployment.
* `test_emotion_detection.py`: Contains unit tests to ensure the accuracy of the NLP application.
* `templates/`: Contains the HTML interface for the application.

## Author
Developed as part of the AI & Software Engineering training program.
