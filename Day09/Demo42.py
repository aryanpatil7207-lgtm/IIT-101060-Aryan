
from langchain_community.document_loaders import TextLoader
filepath = "/Users/aryan/Desktop/IIT-101060-Aryan/Demo41_RAG_Resume_Guide.txt"
loader = TextLoader(filepath)
docs = loader.load()
for doc in docs:
    print(doc.metadata, "\n")
    print(doc.page_content)
    print("=" * 60)