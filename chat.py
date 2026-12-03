from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

load_dotenv()
llm = ChatGroq(model="openai/gpt-oss-20b")

history = [SystemMessage(content="You are a friendly, helpful assistant. Keep answers short and clear.")]

print("Chatbot ready. Type 'quit' to exit.")
while True:
    user_text = input("You: ")
    if user_text.strip().lower() == "quit":
        break
    history.append(HumanMessage(content=user_text))
    reply = llm.invoke(history)
    history.append(AIMessage(content=reply.content))
    print("Bot:", reply.content)