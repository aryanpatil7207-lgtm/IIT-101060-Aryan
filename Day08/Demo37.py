
from langchain_docling.loader import DoclingLoader
from langchain_docling.loader import ExportType
from dotenv import load_dotenv

load_dotenv()
 
pdf_path = "/Users/aryan/Desktop/IIT-101060-Aryan/fake-resumes 2/resume-005.pdf"
loader = DoclingLoader(pdf_path, export_type=ExportType.MARKDOWN) 
docs = loader.load()
print("number of docs:", len(docs))

for doc in docs:
    print(doc, "\n\n")
    