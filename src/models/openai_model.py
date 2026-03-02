from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from src.prompts.yt_summarization_prompt import YTSummarizerPrompt

def OpenAIModel(context: str, question: str, chat_history: list = None):
    llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)
    prompt_template = YTSummarizerPrompt.summarize(context, question)
    
    # Create LCEL chain (modern approach)
    chain = prompt_template | llm | StrOutputParser()

    # Build input dict
    input_dict = {"context": context, "question": question}

    return chain.invoke(input_dict)