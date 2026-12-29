
from langchain_community.document_loaders import CSVLoader
filepath = "/Users/aryan/Desktop/IIT-101060-Aryan/emp_hdr.csv"
loader = CSVLoader(filepath, source_column="empno")
docs = loader.load()
for doc in docs:
    print(doc.metadata, "\n")
    print(doc.page_content)
    print("=" * 60)