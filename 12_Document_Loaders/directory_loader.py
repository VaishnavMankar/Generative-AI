from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader

loader = DirectoryLoader(
    path='books',    #This is our folder or path where our files are present
    glob='*.pdf',    #This line will only search for .pdf files in all the folder
    loader_cls = PyPDFLoader
)

# docs = loader.load()

# print(len(docs))     #This will print the entire three document total length
# print(docs[0].page_content) #In this line of code you can print whichever page data you want. 
# print(docs[0].metadata)     #Note: Now here the page lenth is total of all three pdf in the books folder

# docs = loader.load()

# for document in docs:
#     print(document.metadata)

docs = loader.lazy_load()

for document in docs:
    print(document.metadata)