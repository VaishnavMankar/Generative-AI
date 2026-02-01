from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader('AIML CheatSheet.pdf')

docs = loader.load()

#print(docs)   #Print the entire document in list format
#print(len(docs)) #This will print the total number of document object means number of pages.
print(docs[1].page_content) #This will print all the data inside the document 
print(docs[1].metadata) #This will print the matadata inside the perticular page