import requests
from dotenv import load_dotenv

from langchain.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage

load_dotenv()

# 1. Create a tool that calls the book API
@tool
def search_books(topic: str) -> str:
    """Search Open Library for books on a given topic."""
    
    url = "https://openlibrary.org/search.json"
    
    try:
        response = requests.get(
            url,
            params={
                "q": topic,
                "fields": "title,author_name,first_publish_year",
                "limit": 3
            },
            timeout=10
        )
        
        response.raise_for_status()
        books = response.json().get("docs", [])
        
    except (requests.RequestException, ValueError):
        return "Book search API is unavailable."
        
    if not books:
        return "No matching books found."
        
    results = []
    
    for book in books:
        title = book.get("title", "Unknown")
        authors = ", ".join(book.get("author_name") or ["Unknown"])
        year = book.get("first_publish_year", "Unknown")
        
        results.append(
            f"{title} | {authors} | {year}"
        )
        
    return "\n".join(results)


# 2. Connect Gemini
model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite" # Note: Yeh model name ajeeb lag raha hai, shayad "gemini-1.5-flash" hona chahiye tha.
)

# 3. Give Gemini access to our API tool
model_with_tools = model.bind_tools([search_books])

# 4. Ask the student for a question
question = input("Ask about books: ")

messages = [
    SystemMessage(
        content=(
            "You are a book search assistant. "
            "Use the search_books tool when asked to find books. "
            "Answer using the books returned by the tool. "
            "Do not invent book details."
        )
    ),
    HumanMessage(content=question)
]

# 5. Gemini decides whether to request the tool
ai_response = model_with_tools.invoke(messages)

print("Requested tools:", ai_response.tool_calls)

# 6. Execute the API tool if requested
if ai_response.tool_calls:
    
    messages.append(ai_response)
    
    for call in ai_response.tool_calls:
        # Yahan screenshot thoda blur hai, but aam taur par tool call aise execute hota hai:
        tool_result = search_books.invoke(call["args"])
        
        print("\nAPI Result:")
        print(tool_result)
        
        # Langchain mein tool result ko message ke roop mein append karna hota hai
        from langchain_core.messages import ToolMessage
        messages.append(ToolMessage(content=tool_result, tool_call_id=call["id"]))
        
    # 7. Send the tool results back to Gemini
    final_response = model_with_tools.invoke(messages)
    
    print("\nAI Assistant:")
    print(final_response.text)

else:
    print("\nAI Assistant:")
    print(ai_response.text)