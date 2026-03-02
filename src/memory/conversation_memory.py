from langchain_openai import ChatOpenAI
from langchain.memory import ConversationSummaryMemory
from langchain.chains import ConversationChain

# LLM model
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

# Memory with summarization
memory = ConversationSummaryMemory(
    llm=llm,
    return_messages=True,
)

# Chain
chain = ConversationChain(
    llm=llm,
    memory=memory,
)

# Run conversation
def run():
    chain({"input": "Hi, my name is Rohit."})
    chain({"input": "I am learning LangChain."})
    res = chain({"input": "What is my name?"})
    print(res["response"])

run()