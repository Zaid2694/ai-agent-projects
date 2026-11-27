from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()
def check_seats(batch:str)->dict:
    """
    Check available workshop seats.

    Args:
    batch:Workshop batch day,such as Saturday or Sunday.

    """
    seats={"Saturday":3,"Sunday" :0}

    if batch not in seats:
        return{"error" :"Batch not found"}
    return{"batch":batch,"available_seats":seats[batch]}

client=genai.Client()

questions="How many seats are avaiable in Saturday's batch?"

response=client.models.generate_content(
model="gemini-3.1-flash-lite",
    contents=questions,
    config=types.GenerateContentConfig(
        tools=[check_seats],
        automatic_function_calling=types.AutomaticFunctionCallingConfig(
            disable=True
        ),
        tool_config=types.ToolConfig(
            function_calling_config=types.FunctionCallingConfig(
                mode="ANY"
            )
        )
    )
)

if not response.function_calls:
    raise RuntimeError("Gemini did not raise function request")

call=response.function_calls[0]

print("Function requested.",call.name)
print("Arguments",call.args)

if call.name != "check_seats":
    raise ValueError("Unknown function requested")
result=check_seats(batch=call.args["batch"])

print("Function result : ",result)

final_response=client.models.generate_content(
    model="gemini-3.1-flash-lite",
    contents=[
        types.Content(
            role="user",
            parts=[types.Part.from_text(text=questions)]
        ),
        response.candidates[0].content,
        types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=call.name,
                    response={"result":result}
                )
            ]
        )
    ]
)

print("Gemini: ",final_response.text)
client.close()