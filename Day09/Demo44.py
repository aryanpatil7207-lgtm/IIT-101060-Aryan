
from langchain_community.document_loaders import DirectoryLoader
from langchain_community.document_loaders import TextLoader
dirpath = "/Users/aryan/Desktop/IIT-101060-Aryan/Day09/The_Little_Inventor.book"
loader = DirectoryLoader(dirpath, 
                glob=["**/*.txt"],
                loader_cls=TextLoader)
docs = loader.load()
for doc in docs:
    print(doc.metadata, "\n")
    print(doc.page_content)
    print("=" * 60)