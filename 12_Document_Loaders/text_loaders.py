from langchain_community.document_loaders import TextLoader
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model = 'gemini-2.5-flash')

prompt = PromptTemplate(
    template = 'write a summary for the following poem - \n {poem}',
    input_variables = ['poem']
)

parser = StrOutputParser()

# Initialize the loader
loader = TextLoader('cricket.txt', encoding='utf-8')

# Load the document
docs = loader.load()

# Print the content
print(docs)
print(type(docs))
print(len(docs))
print(docs[0])               #This will print the entire thing bothe the content and matadata
print(docs[0].page_content)  #This will only print the main content of the document
print(docs[0].metadata)      #This will only print the mata data of the document

chain = prompt | model | parser

print (chain.invoke({'poem':docs[0].page_content}))
 