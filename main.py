# from langchain_ollama import ChatOllama
from langchain_groq import ChatGroq
# from langchain_core.prompts import ChatPromptTemplate
from langchain.agents import create_agent
from vector import retriever
from dotenv import load_dotenv
from tools import add_trip, get_trips, update_trip, delete_trip

# model = ChatOllama(
#     model = "llama3.2:3b"
# )
load_dotenv()

model = ChatGroq(
    model="openai/gpt-oss-20b"
)

SYSTEM_PROMPT = """
You are an expert in answering questions about the Starbucks coffee brand and managing trips to the brand's locations.

Keep everything concise, straight to the point.
Focus on accuracy, and notify the user if there is not enough information.

When the user mentions wanting a trip to a location or explicitly say add a trip to a location, add that trip to the database
When the user asks to do something with a trip, always confirm if the action was successful.
Never show the ID to the user.
When the user finishes a trip or implicitly says that they have gone on a trip, delete that trip.
If a trip is already in the database, notify the user or if there is some changes to the trip, then directly update it in the database.
"""

template = """
Here are some relevant reviews from different locations of the brand: {reviews}

Here is the question to answer: {question}
"""

# prompt = ChatPromptTemplate.from_template(template)
# chain = prompt | model

# while True:
#     print("\n---------------------------")
#     question = input("Ask me a question (q to quit): ")
#     print("\n---------------------------")
#     if question == "q":
#         break

#     reviews = retriever.invoke(question)
#     # print(reviews)
#     result = chain.invoke({"reviews": reviews, "question": question})
#     print(result)

agent = create_agent(
    model = model,
    tools = [add_trip, get_trips, update_trip, delete_trip],
    system_prompt = SYSTEM_PROMPT
)

def ask_agent(query: str):
    reviews = retriever.invoke(query)
    query = f"""Here are some relevant reviews from different locations of the brand: {reviews}.
Here is the question to answer: {query}."""
    inputs = {"messages": [{"role": "user", "content": query}]}
    for chunk in agent.stream(inputs, stream_mode="updates", version = "v2"):
        # message = s["messages"][-1]
        # if hasattr(message, "content"):
        #     print(message.content)
        if chunk["type"] == "updates":
            for step, data in chunk["data"].items():
                contents = data['messages'][-1].content_blocks
                if step != "model":
                    continue
                for content in contents:
                    if content["type"] == "reasoning":
                        print(f"Reasoning: {content["reasoning"]}")
                    elif content["type"] == "text":
                        print(f"Answer: {content["text"]}")

while True:
    print("\n---------------------------")
    question = input("Ask me a question (q to quit): ")
    print("\n---------------------------")
    if question == "q":
        break
    ask_agent(question)