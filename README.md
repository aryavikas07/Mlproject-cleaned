# Flask FWI Prediction

Portfolio-quality Flask app for predicting Fire Weather Index (FWI) from weather observations using a saved preprocessing scaler and trained regression model.

## Project Structure

- `application.py`: thin entrypoint used to run the Flask app.
- `app/`: application package for config, schema, validation, and prediction services.
- `templates/home.html`: responsive UI for the prediction workflow.
- `static/style.css`: portfolio-facing visual design and layout styling.
- `models/`: saved scaler and model artifacts.
- `tests/test_app.py`: lightweight end-to-end route tests with a fake predictor.
- `archive/training/`: preserved notebooks and datasets from model development.
- `requirements.txt`: minimal runtime dependencies.

## Setup

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run

```bash
python application.py
```

The app starts on `http://127.0.0.1:5001/`.

## Docker

Build the image:

```bash
docker build -t flask-fwi-predictor .
```

Run the container:

```bash
docker run --rm -p 5001:5001 flask-fwi-predictor
```

The app will be available at `http://127.0.0.1:5001/`.

## Docker Compose

Start with Compose:

```bash
docker compose up --build
```

Run in the background:

```bash
docker compose up --build -d
```

Stop the Compose service:

```bash
docker compose down
```

## Test

```bash
python -m unittest tests.test_app
```

## Model Inputs

The prediction form expects these inputs in this order:

- `Temperature`
- `RH`
- `Ws`
- `Rain`
- `FFMC`
- `DMC`
- `ISI`
- `Classes`
- `Region`

Notes:

- `Region` is encoded as `0 = Bejaia Region`, `1 = Sidi-Bel Abbes Region`, based on the archived training notebook logic.
- `Classes` is encoded as `0 = not fire`, `1 = fire`, based on the archived training notebook logic.
- The saved scaler/model still expect numeric input, so the UI uses explicit encoded selectors for categorical fields.
- The runtime app uses centralized field definitions and validation so the form, validation rules, and route logic stay aligned.

## Archived Files

Training notebooks and datasets were moved to `archive/training/` so the runtime app stays separated from experimentation assets.

## Known Cleanup Left

- An empty folder named `Ridge Lassso Elastic Regression Practicals/` may still exist if Windows is holding a lock on it. It is not used by the app.
