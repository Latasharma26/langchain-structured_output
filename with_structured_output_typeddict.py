from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from typing import TypedDict
load_dotenv()
model = ChatOpenAI(model='gpt-4', temperature=0)
#schema
class Review(TypedDict):
   Summary: str
   Sentiment: str

structured_output = model.with_structured_output(Review)
result = structured_output.invoke("The hardware is great,but the software feel bloated and unresponsive. There are too many pre-installed apps that I never use and just take up space. Battery life is decent, but could be better for heavy users.Hopefully future updates will improve performance and fix bugs.")

print(result)
print(result['Summary'])
print(result['Sentiment'])

