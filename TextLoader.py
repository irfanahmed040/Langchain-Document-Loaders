from langchain_community.document_loaders import TextLoader
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI()

prompt = PromptTemplate (
    template= "write a summary of the following text : \n{text}",
    input_variables=['text']
)

parser = StrOutputParser()

loader  = TextLoader('cricket.txt', encoding='utf-8')


docs = loader.load()

print(docs)

print(len(docs))

print(type(docs))

print(docs[0].metadata)

print(docs[0].page_content)

chain = prompt | model | parser
print(chain.invoke({'text': docs[0].page_content}))