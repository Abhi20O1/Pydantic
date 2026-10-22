# Pydantic Validation Practice

A focused Python example showing how Pydantic models can validate nested patient data, coerce compatible input types, enforce domain rules, and expose computed fields.

## Demonstrated concepts

- Nested `Address` and `Patient` models
- Typed fields and URL validation
- Custom email-domain validation
- Cross-field validation for emergency contacts
- Computed BMI output
- Validation errors from invalid input

## Run

```bash
python -m venv .venv
source .venv/bin/activate       # Windows: .venv\Scripts\activate
pip install pydantic email-validator
python Pydantic.py
```

The sample data is synthetic and exists only to demonstrate validation. Update the example before using this pattern in an application.
