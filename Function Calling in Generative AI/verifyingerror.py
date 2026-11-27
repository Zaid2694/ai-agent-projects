import json
from jsonschema import validate , ValidationError

with open("Function Calling in Generative AI/student_schema.json") as file:
    schema=json.load(file)

student={
    "name" : "hammad",
    "age":21,
    "course":"Python"
}

try:
    validate(instance=student,schema=schema)
    print("validate student information")

except ValidationError as error:
    print("invalid",error.message)
