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

## Machine-learning algorithm

MediCheck uses the **Random Forest Classifier** algorithm from scikit-learn for all four disease predictions.

Random Forest creates many decision trees from the training data. Each tree makes a prediction, and the final result is selected by majority vote. This approach works well for health data because it can use several numeric inputs together, such as age, glucose, blood pressure, and lab-test values.

For each disease, the model receives the values entered in the form and returns one of two classes:

- `1` - High Risk
- `0` - Low Risk

## Datasets

The datasets used to train the models are included in the `datasets/` folder.

| Prediction | Dataset file | Records | High-risk records | Low-risk records |
|---|---|---:|---:|---:|
| Diabetes | `diabetes.csv` | 768 | 305 | 463 |
| Heart disease | `heart.csv` | 800 | 460 | 340 |
| Liver disease | `liver.csv` | 583 | 575 | 8 |
| Kidney disease | `kidney.csv` | 600 | 572 | 28 |

Each dataset contains health details and a known outcome label. The label is used while training so the model can learn patterns associated with the two result classes.

## Model evaluation

Each dataset was split into 80% training data and 20% test data with a stratified split. The following results were recorded in `train_models.ipynb`:

| Model | Test records | Accuracy | Important finding |
|---|---:|---:|---|
| Diabetes | 154 | 100.0% | Promising result, but it needs validation with new unseen data. |
| Heart disease | 160 | 100.0% | Promising result, but it needs validation with new unseen data. |
| Liver disease | 117 | 98.3% | Did not identify either of the two low-risk test records. |
| Kidney disease | 120 | 95.8% | Identified only 1 of 6 low-risk test records. |

Accuracy alone is not enough for medical-risk prediction. The liver and kidney datasets have very few low-risk records, so their high accuracy scores are affected by class imbalance. Macro F1 scores in the notebook are 0.50 for liver and 0.63 for kidney, showing that these models need improvement.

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
