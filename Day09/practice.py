
from bs4 import BeautifulSoup 
from langchain_community.document_loaders import WebBaseLoader

URL = "https://www.amazon.in/?&linkCode=ll2&tag=aomamazon-21&linkId=bfbc29305890ed3b6fc5f741f849b7c4&ref_=as_li_ss_tl"
loader = WebBaseLoader(URL)
docs = loader.load()
for doc in docs:
    print(doc.metadata, "\n")
    print(doc.page_content)
    print("=" * 60)