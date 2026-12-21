import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

class LLM:

    def __init__(self):

        self.api_key = os.getenv("GEMINI_API_KEY")

        if not self.api_key:
            raise ValueError("GEMINI_API_KEY not found")

        self.llm = ChatGoogleGenerativeAI(
            model="gemini-3.1-flash-lite",
            google_api_key=self.api_key,
            temperature=0
        )

    def with_structured_output(self, schema):

        return self.llm.with_structured_output(schema=schema)


if __name__ == "__main__":

    # Initialise LLM
    llm = LLM()

    # Send a test prompt
    response = llm.llm.invoke("Hi")

    # Print response
    print(response.content[0]['text'])