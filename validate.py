import yaml
import json
from jsonschema import ValidationError
from jsonschema.validators import Draft202012Validator


with open("./schemas/demo.schemas.json", "r") as f:
    schema = json.load(f)

with open("./config.yml", "r") as f:
    data = yaml.safe_load(f)

validator = Draft202012Validator(
    schema=schema, format_checker=Draft202012Validator.FORMAT_CHECKER
)

try:
    validator.validate(data)
    print("Configuration file is valid")
except ValidationError as e:
    print("Configuration file is invalid")
    print(e.message)
    print(f"Path: {list(e.path)}")
    exit(1)
