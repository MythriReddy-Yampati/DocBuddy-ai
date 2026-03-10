import os
from dotenv import load_dotenv
from azure.core.credentials import AzureKeyCredential
from azure.search.documents import SearchClient
from pypdf import PdfReader

# Load environment variables
load_dotenv()

endpoint = os.getenv("AZURE_SEARCH_ENDPOINT")
key = os.getenv("AZURE_SEARCH_KEY")
index_name = "academic-documents"

# Connect to Azure Search
client = SearchClient(endpoint=endpoint,
                      index_name=index_name,
                      credential=AzureKeyCredential(key))

folder = "data"

print("Starting document indexing...")

for file in os.listdir(folder):
    if file.endswith(".pdf"):

        path = os.path.join(folder, file)
        reader = PdfReader(path)

        text = ""

        for page in reader.pages:
            text += page.extract_text()

        doc = {
            "id": file.replace(".pdf",""),
            "content": text
        }

        client.upload_documents(documents=[doc])

        print("Indexed:", file)