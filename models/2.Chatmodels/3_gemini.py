from langchain_google_genai import ChatGoogleGenerativeAI

from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model='Gemini-3.5', temperature = 0.3)
result = model.invoke("what do you mean by Anthropic API?")
print(result.content)