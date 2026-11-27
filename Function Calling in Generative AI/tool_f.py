from langchain.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage

load_dotenv()

@tool
def check_seats(batch:str)->str:
    """Check avaliable seats in workshop batch."""
    seats={"saturday":3,"sunday":0}
    count=seats.get(batch.lower())
    if count is None:
        return "Batch not found."
    return f"{count} seats available on batch {batch}"


   

@tool
def check_fee(course:str)->str:
    """Check the fee of a course"""
    fees={"python":3000,"stack developer":5900}
    fee= fees.get(course.lower())
    if fee is None:
        return "Course  not found"
    return f"The fee is PKR{fee}"

model=ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite"
)

model_with_tools=model.bind_tools([check_seats,check_fee])

question="How many seats are available on saturday?"
messages=[HumanMessage(content=question)]

response=model_with_tools.invoke(
    messages
)

# keep original response
messages.append(response)



available_tools={
    "check_seats":check_seats,
    "check_fee":check_fee
}

for call  in response.tool_calls:
    selected_tool=available_tools.get(call["name"])

    if selected_tool is None:
        raise ValueError("Unknow tool requested")
    result=selected_tool.invoke(call)

    print("Total result",result.text)
    messages.append(result)

if response.tool_calls:
    final_response=model_with_tools.invoke(messages)
    print("Gemini: ",final_response.text)
else:
    print("Gemini",response.text)

#print(response.tool_calls)
# print(check_seats.name)
# print(check_seats.description)
# print(check_seats.args)"