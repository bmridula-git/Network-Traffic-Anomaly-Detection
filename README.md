# Machine Learning-Based Network Intrusion Detection

## Overview

A machine learning-based Intrusion Detection System (IDS) developed to identify and classify network traffic as **Normal** or **Attack**.

The project covers network traffic analysis, data preprocessing, machine learning classification, model evaluation, and a real-time client-server detection prototype.

## Technologies

- Python
- Pandas & NumPy
- Scikit-learn
- MLP Neural Network
- TCP Socket Programming

## Key Components

- Exploratory analysis of network traffic and feature relationships
- Preprocessing and encoding of network traffic features
- Machine learning-based intrusion classification
- Random Forest and Decision Tree models
- Multi-Layer Perceptron (MLP) neural network
- Model evaluation using accuracy, precision, recall and F1-score
- Comparative analysis of different detection approaches
- Real-time client-server communication for traffic classification

## Real-Time IDS Prototype

A client-server prototype was implemented to simulate real-time intrusion detection.

The client sends network traffic features to the detection server through a TCP connection. The server processes the received features using the selected detection model and returns a classification:

- `NORMAL`
- `ATTACK`

This demonstrates the integration of machine learning with a real-time network communication workflow.

## Workflow

[Project Workflow](screenshots/workflow.png)

## Architecture

[IDS Architecture](screenshots/ids-architecture.png)

## Project Structure

```text
Network-Traffic-Anomaly-Detection/
├── README.md
└── screenshots/
    ├── workflow.png
    └── ids-architecture.png
```
## Note

This is an academic project. Datasets and complete implementation details have not been included.
