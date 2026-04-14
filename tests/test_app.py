import unittest

from app import create_app


class FakePredictor:
    def predict(self, values):
        return sum(values)


class FlaskAppTests(unittest.TestCase):
    def setUp(self):
        self.app = create_app(predictor=FakePredictor())
        self.app.config["TESTING"] = True
        self.client = self.app.test_client()

    def test_home_page_loads(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"FWI Prediction Dashboard", response.data)

    def test_prediction_success(self):
        response = self.client.post(
            "/predictdata",
            data={
                "Temperature": "29",
                "RH": "57",
                "Ws": "18",
                "Rain": "0",
                "FFMC": "65.7",
                "DMC": "3.4",
                "ISI": "1.3",
                "Classes": "0",
                "Region": "0",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Estimated Fire Weather Index", response.data)
        self.assertIn(b"174.4", response.data)

    def test_prediction_rejects_invalid_region(self):
        response = self.client.post(
            "/predictdata",
            data={
                "Temperature": "29",
                "RH": "57",
                "Ws": "18",
                "Rain": "0",
                "FFMC": "65.7",
                "DMC": "3.4",
                "ISI": "1.3",
                "Classes": "0",
                "Region": "9",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Region must be 0 for Bejaia or 1 for Sidi-Bel Abbes.", response.data)


if __name__ == "__main__":
    unittest.main()
