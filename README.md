# 🩺 AI-Based Thermal Drift Compensation for Implantable Pressure Sensors


## 📌 Project Overview

This project focuses on the study and design of an implantable blood pressure sensor, with particular emphasis on reducing thermal drift in piezoresistive pressure sensors.

Temperature variations can significantly affect sensor measurements, leading to inaccuracies and reduced reliability.

To address this challenge, we developed an AI-based compensation approach using an Artificial Neural Network (ANN) to estimate and correct thermal measurement errors.

The solution also includes an interactive web application that allows users to analyze experimental data, visualize sensor behavior, compare performances and apply thermal compensation.

## 🎯 Objectives

- Study the behavior of piezoresistive pressure sensors.
- Analyze the impact of temperature variations on sensor measurements.
- Evaluate thermal drift under different experimental conditions.
- Develop an ANN model to estimate thermal measurement errors.
- Implement a digital compensation approach using TensorFlow.
- Build an interactive application for data analysis and visualization.

## 🛠️ Technologies & Tools

| Technology | Purpose |
|---|---|
| Python | Programming and data processing |
| TensorFlow | Neural network development and training |
| Streamlit | Interactive web application |
| Firebase | User authentication and account management |
| Excel | Experimental data management |
| Visual Studio Code | Development environment |
| StarUML | UML modeling |

## 🧠 Machine Learning Approach

An Artificial Neural Network (ANN) was selected to model the relationship between temperature, pressure and thermal measurement errors.

**Model architecture:**

- Input: Temperature and pressure.
- Hidden layer 1: 64 neurons, ReLU activation.
- Hidden layer 2: 32 neurons, ReLU activation.
- Output: 1 neuron predicting thermal error.

**Training configuration:**

- Framework: TensorFlow
- Optimizer: Adam
- Loss function: Mean Squared Error (MSE)
- Training duration: 100 epochs

## 📊 Application Features

The application provides several functionalities:

### 1. User Authentication
- User login and authentication.
- Account management through Firebase.

### 2. Thermal Drift Analysis
- Import experimental Excel files.
- Analyze temperature and pressure measurements.
- Visualize sensor voltage variations.

### 3. Sensor Performance Benchmarking
- Compare multiple pressure sensors.
- Select pressure values for comparative analysis.
- Visualize experimental measurements.

### 4. Thermal Compensation
- Predict thermal measurement errors using the trained ANN.
- Apply digital correction to measured voltage values.
- Compare experimental and corrected measurements.

## 📈 Model Performance

Training results reported in the project:

| Metric | Value |
|---|---:|
| Final MSE | 0.0906 |
| Final MAE | 0.2335 |

These metrics describe the model's training performance. Further validation on independent experimental data would be necessary to assess its generalization.

## 🖥️ Application Preview

Add screenshots of the application here:

- Authentication interface
- Thermal drift analysis
- Sensor benchmarking
- Thermal compensation interface

## 🚀 Installation & Usage


Install the project dependencies (once the requirements file is available):

```bash
pip install -r requirements.txt
```

Launch the Streamlit application:

```bash
streamlit run app.py
```

Note: Firebase configuration and trained model files must be provided according to the project setup.

## 🔮 Future Improvements

- Expand the experimental dataset.
- Improve model generalization using additional sensor measurements.
- Explore alternative neural network architectures.
- Optimize the model for low-power embedded systems.
- Conduct further experimental validation.
- Investigate patient-specific calibration approaches.


## ⚠️ Disclaimer

This project is an academic research and engineering prototype. It is not a certified medical device and has not been validated for clinical use.

---

⭐ If you find this project interesting, feel free to explore the repository and its implementation.
