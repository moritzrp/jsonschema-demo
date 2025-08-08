import yaml
import json
from jsonschema import ValidationError
from jsonschema.validators import Draft202012Validator, extend


def items_unique_properties(validator, properties, instance, schema):
    for property in properties:
        seen = []
        for item in instance:
            item_value = item.get(property, None)
            if item_value:
                if item_value not in seen:
                    seen.append(item_value)
                else:
                    yield ValidationError(
                        f"Duplicate property {property} with value {item_value}"
                    )


with open("./schemas/demo.schemas.json", "r") as f:
    schema = json.load(f)

with open("./config.yml", "r") as f:
    data = yaml.safe_load(f)

CustomValidator = extend(
    Draft202012Validator, validators={"itemsUniqueProperties": items_unique_properties}
)
validator = CustomValidator(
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
