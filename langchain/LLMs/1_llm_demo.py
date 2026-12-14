# from langchain_openai import OpenAI
# from dotenv import load_dotenv
# load_dotenv()
# llm = OpenAI(model='gpt-3.5-turbo-instruct')
# result = llm.invoke("What is the capital of India")
# print(result)



from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()
llm = ChatOpenAI(model="gpt-4.1-mini")

result = llm.invoke("What is the capital of India?")
print(result.content)