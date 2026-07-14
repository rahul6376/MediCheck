# MediCheck

MediCheck is a beginner-friendly Flask web app that estimates the risk of diabetes, heart disease, kidney disease, or liver disease from health information.

> This project is for learning and awareness only. It is not a medical diagnosis. Always consult a qualified healthcare professional.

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
2. Enter the requested health values. Example values and units are shown in the form.
3. Select **Predict** to see the risk result.

## Project files

- `app.py` - Flask application
- `templates/` - website pages
- `models/` - trained prediction models
- `datasets/` - datasets used for training
- `train_models.ipynb` - model-training notebook

## Important note about results

The prediction is only an estimate from the supplied data. It must not be used to make medical decisions or replace professional medical advice.
