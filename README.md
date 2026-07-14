# MediCheck

MediCheck is a beginner-friendly Flask web app that estimates the risk of diabetes, heart disease, kidney disease, or liver disease from health information.

> This project is for learning and awareness only. It is not a medical diagnosis. Always consult a qualified healthcare professional.

## Live project

Use the deployed application here: [medi-check-tau.vercel.app](https://medi-check-tau.vercel.app/)

## What this project does

1. The user chooses a disease prediction page.
2. The user enters health values, using the units and example values shown in the form.
3. Flask sends the values to the trained machine-learning model.
4. The app displays a high-risk or low-risk result with a medical disclaimer.

The project includes four Random Forest models:

- Diabetes
- Heart disease
- Kidney disease
- Liver disease

## Requirements

- Python 3.10 or later
- pip

## Run the project

Open a terminal in this project folder and run:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

If `python` is not recognised, use:

```powershell
py app.py
```

Then open http://127.0.0.1:5000 in your browser.

## How to use it

1. Select a disease from the home page.
2. Enter the requested health values. Use the unit shown in brackets, such as `mg/dL`, `mm Hg`, or `g/dL`.
3. Select **Predict** to see the risk result.

Only enter values from a real medical report or use sample values for testing. Do not guess medical values for health decisions.

## Project files

- `app.py` - Flask application
- `templates/` - website pages
- `models/` - trained prediction models
- `datasets/` - datasets used for training
- `train_models.ipynb` - model-training notebook

## How the models were trained

The training notebook splits each dataset into training data and test data, then trains a Random Forest classifier. The saved `.pkl` files in `models/` are loaded by `app.py` when the website starts.

To retrain a model, open `train_models.ipynb`, run its cells, and keep the generated model files inside `models/`.

## Important note about results

The prediction is only an estimate from the supplied data. It must not be used to make medical decisions or replace professional medical advice.

The liver and kidney datasets are heavily imbalanced, so their accuracy scores can look high even when they do not identify low-risk cases well. Improve these models with balanced data, cross-validation, and external testing before using them beyond a learning project.
