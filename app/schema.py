from dataclasses import dataclass


@dataclass(frozen=True)
class FieldDefinition:
    name: str
    label: str
    placeholder: str
    help_text: str = ""
    step: str = "any"


@dataclass(frozen=True)
class SelectFieldDefinition:
    name: str
    label: str
    help_text: str
    options: tuple[tuple[str, str], ...]


NUMERIC_FIELDS = (
    FieldDefinition("Temperature", "Temperature", "e.g. 29", "Air temperature input."),
    FieldDefinition("RH", "Relative Humidity", "e.g. 57", "Relative humidity percentage."),
    FieldDefinition("Ws", "Wind Speed", "e.g. 18", "Wind speed used by the model."),
    FieldDefinition("Rain", "Rain", "e.g. 0.0", "Rainfall reading for the day."),
    FieldDefinition("FFMC", "FFMC", "e.g. 65.7", "Fine Fuel Moisture Code."),
    FieldDefinition("DMC", "DMC", "e.g. 3.4", "Duff Moisture Code."),
    FieldDefinition("ISI", "ISI", "e.g. 1.3", "Initial Spread Index."),
)

SELECT_FIELDS = (
    SelectFieldDefinition(
        name="Classes",
        label="Classes",
        help_text="Encoded model input: 0 = not fire, 1 = fire.",
        options=(("0", "0 - Not Fire"), ("1", "1 - Fire")),
    ),
    SelectFieldDefinition(
        name="Region",
        label="Region",
        help_text="Encoded model input: 0 = Bejaia, 1 = Sidi-Bel Abbes.",
        options=(
            ("0", "0 - Bejaia Region"),
            ("1", "1 - Sidi-Bel Abbes Region"),
        ),
    ),
)

FEATURE_FIELDS = NUMERIC_FIELDS + SELECT_FIELDS
VALID_SELECT_VALUES = {field.name: {value for value, _ in field.options} for field in SELECT_FIELDS}


def empty_form_data():
    return {field.name: "" for field in FEATURE_FIELDS}
