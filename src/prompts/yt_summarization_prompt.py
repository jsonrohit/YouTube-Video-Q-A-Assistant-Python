from langchain_core.prompts import PromptTemplate

class YTSummarizerPrompt:
    @staticmethod
    def summarize(context, question):
        prompt = PromptTemplate(
            input_variables=["context", "question"],
            template="""You are a helpful YouTube video summarizer assistant.

                Use the following context to answer the question.

                Context:
                {context}

                Question:
                {question}

                Answer:
                """
                        )
        return prompt