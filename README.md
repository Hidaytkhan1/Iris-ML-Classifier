# Machine Learning-Based Classification Model for Iris Flower Species Identification

A complete end-to-end machine learning project that predicts Iris flower species from sepal length, sepal width, petal length, and petal width. The project uses a Random Forest Classifier, modular Python components, custom logging, exception handling, and a modern Flask web interface.

## Project Overview

The application classifies an Iris flower as:

- Setosa
- Versicolor
- Virginica

After prediction, the web app displays the predicted species, confidence percentage, flower illustration, species description, and a useful flower fact.

## Technologies Used

- Python
- Flask
- Scikit-learn
- Pandas
- NumPy
- Matplotlib
- Seaborn
- HTML, CSS, JavaScript

## Project Structure

```text
iris-flower-classification/
├── artifacts/
├── logs/
├── notebooks/
│   ├── 1_EDA.ipynb
│   └── 2_Model_Training.ipynb
├── src/
│   ├── logger.py
│   ├── exception.py
│   ├── utils.py
│   ├── components/
│   │   ├── data_ingestion.py
│   │   ├── data_transformation.py
│   │   └── model_trainer.py
│   └── pipeline/
│       └── prediction_pipeline.py
├── templates/
│   └── index.html
├── static/
│   ├── style.css
│   ├── script.js
│   └── images/
├── model/
│   └── iris_model.pkl
├── app.py
├── setup.py
├── requirements.txt
└── README.md
```

## Installation

```bash
cd iris-flower-classification
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

On macOS or Linux:

```bash
source venv/bin/activate
```

## Train The Model

```bash
python -m src.components.model_trainer
```

This creates:

- `artifacts/iris.csv`
- `artifacts/train.csv`
- `artifacts/test.csv`
- `artifacts/preprocessor.pkl`
- `artifacts/label_encoder.pkl`
- `artifacts/model.pkl`
- `model/iris_model.pkl`

## Run The Flask App

```bash
python app.py
```

Open:

```text
http://localhost:5000
```

## Screenshots

Add screenshots of the homepage, prediction form, dark mode, and result card in this section after running the app.

## Features

- Random Forest Classifier
- Prediction confidence percentage
- Species image and description
- Dark mode toggle
- Reset button
- Flower facts section
- Loading animation
- Modern gradient and glassmorphism UI
- Logging with timestamped log files
- Custom exception handling
- Deployment-ready Flask structure

## Deployment Notes

For Render or Heroku, use a production server such as Gunicorn:

```bash
gunicorn app:app
```

Make sure the trained model files are generated before deployment or included as build artifacts.

## Future Improvements

- Add model comparison dashboard
- Add user prediction history
- Add API authentication for production use
- Add Docker support
- Add automated CI tests
