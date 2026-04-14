import pickle


class ModelPredictor:
    def __init__(self, model_path, scaler_path):
        with model_path.open("rb") as model_file:
            self.model = pickle.load(model_file)
        with scaler_path.open("rb") as scaler_file:
            self.scaler = pickle.load(scaler_file)

    def predict(self, values):
        scaled_data = self.scaler.transform([values])
        return self.model.predict(scaled_data)[0]
