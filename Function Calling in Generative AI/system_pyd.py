from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

#define information
class Student(BaseModel):
    name:str
    degree:str
    course:str

#genai connect
model=ChatGoogleGenerativeAI(
    model="gemini-3.1-flash-lite"
)

structued_model=model.with_structured_output(
    Student,
    method="json_schema"
)

student=structued_model.invoke(
    "I am uzma, BCS graduate intrsted"
    "in the python copurse. Extract my details."
)

print(student.name)
print(student.degree)
print(student.course)