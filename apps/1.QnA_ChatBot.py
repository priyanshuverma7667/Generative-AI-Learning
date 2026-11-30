from dotenv import load_dotenv

load_dotenv()

from langchain_google_genai import ChatGoogleGenerativeAI
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite" , 
    timeout=30,
    max_retries=2,
)

while True:
    query = input("User: ") 

    if query.lower() in ["quit","exit","leave","end"]:
        print("Bye...👋 Thanks For using me 🤗 I hope your are satisfied.")
        break

    res = llm.invoke(query)
    print("Google AI : ",res.text,"\n")