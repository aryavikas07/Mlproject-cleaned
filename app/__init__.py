from flask import Flask, render_template, request

from .config import Config
from .schema import FEATURE_FIELDS, NUMERIC_FIELDS, SELECT_FIELDS, empty_form_data
from .services import ModelPredictor
from .validation import validate_form_data


def create_app(config_object=Config, predictor=None):
    app = Flask(
        __name__,
        template_folder="../templates",
        static_folder="../static",
    )
    app.config.from_object(config_object)

    if predictor is None:
        predictor = ModelPredictor(
            model_path=app.config["MODEL_PATH"],
            scaler_path=app.config["SCALER_PATH"],
        )

    app.extensions["predictor"] = predictor

    def render_home(form_data=None, error=None, results=None):
        return render_template(
            "home.html",
            form_data=form_data or empty_form_data(),
            error=error,
            results=results,
            numeric_fields=NUMERIC_FIELDS,
            select_fields=SELECT_FIELDS,
        )

    @app.route("/")
    def index():
        return render_home()

    @app.route("/predictdata", methods=["GET", "POST"])
    def predict_datapoint():
        if request.method == "GET":
            return render_home()

        form_data = {
            field.name: request.form.get(field.name, "").strip()
            for field in FEATURE_FIELDS
        }
        validated_values, error = validate_form_data(form_data)
        if error:
            return render_home(form_data=form_data, error=error)

        try:
            prediction = app.extensions["predictor"].predict(validated_values)
        except Exception:
            app.logger.exception("Prediction failed")
            return render_home(
                form_data=form_data,
                error="Prediction failed due to an internal error.",
            )

        return render_home(
            form_data=form_data,
            results=round(prediction, 3),
        )

    return app
