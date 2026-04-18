from langchain_anthropic import ChatAnthropic

from dotenv import load_dotenv

load_dotenv()

model = ChatAnthropic(model='haiku-4.6', temperature= 0.3)

result = model.invoke("What is quantum computing?")

print(result.content)