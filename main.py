from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from dotenv import load_dotenv
from src.services.fetch_transcript import fetch_and_save_transcript
from src.prompts.yt_summarization_prompt import YTSummarizerPrompt
from fastapi import FastAPI
from apis.routers.transcript_route import router as transcript_router

# Base.metadata.create_all(bind=engine)
load_dotenv()

print("\033[92mDatabase connection established successfully.\033[0m")


app = FastAPI()
app.include_router(transcript_router)

# 1. Load LLM
# llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)

# # 2. Read text data
# context = ""
# try:
#     with open("/Users/makemyinfra/Desktop/py/project/src/logs/transcript_9a4izd3Rvdw.txt", "r") as f:
#         context = f.read()
#         # print(context)
# except FileNotFoundError:
#     print("data.txt not found!")
# except Exception as e:
#     print(f"Error: {e}")

# question = input("Enter your question about the video: ")

# # 3. Create prompt
# prompt = YTSummarizerPrompt.summarize(context, question)

# # Print the prompt with color (e.g., yellow)
# print(f"\033[93m{prompt.format(context=context, question=question)}\033[0m")

# # 4. Create chain
# chain = LLMChain(llm=llm, prompt=prompt)

# response = chain.run(context=context, question=question)

# print(f"\033[94m{response}\033[0m")