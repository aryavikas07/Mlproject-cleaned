from .schema import FEATURE_FIELDS, VALID_SELECT_VALUES


def validate_form_data(form_data):
    values = []
    for field in FEATURE_FIELDS:
        raw_value = form_data.get(field.name, "").strip()
        if not raw_value:
            return None, f"Missing input: {field.label}"

        valid_options = VALID_SELECT_VALUES.get(field.name)
        if valid_options and raw_value not in valid_options:
            if field.name == "Classes":
                return None, "Classes must be 0 for not fire or 1 for fire."
            if field.name == "Region":
                return None, "Region must be 0 for Bejaia or 1 for Sidi-Bel Abbes."

        try:
            values.append(float(raw_value))
        except ValueError:
            return None, "Please enter valid numeric values for all fields."

    return values, None
