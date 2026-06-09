from csv import Error
from dotenv import load_dotenv
import os

load_dotenv()

if __name__ == "__main__":
    print("hello langgraph")
    try:
        api = os.getenv("OPENROUTER_API_KEY")
        print(api)
    except:
        print("error")
