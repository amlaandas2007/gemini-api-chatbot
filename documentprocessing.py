import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

from google import genai
from google.genai import types # for parts

client = genai.Client(api_key=api_key)

### For documents in the internet
# import httpx 

# doc_url = "https://discovery.ucl.ac.uk/id/eprint/10089234/1/343019_3_art_0_py4t41_convrt.pdf"  
# doc_data = httpx.get(doc_url).content
prompt = "Summarize the document"
# pdf = types.Part.from_bytes(
#     data= doc_data,
#     mime_type="application/pdf"
# )
####


## for local files
# import pathlib 
# filepath = pathlib.Path('pdfs/sample.pdf')
# doc_data = filepath.read_bytes()


### For large pdf files
import httpx
import io
long_context_pdf_path = "https://www.nasa.gov/wp-content/uploads/static/history/alsj/a17/A17_FlightPlan.pdf"
doc_data = io.BytesIO(httpx.get(long_context_pdf_path).content)  #this will keep te data in memory not in disk

pdf = client.files.upload(                  ##this method for large size pdf
    file=doc_data,
    config={
        "mime_type" : "application/pdf"
    }
)

response = client.models.generate_content(
    model = "gemini-3.6-flash",
    content = [ pdf, prompt],
    config=types.GenerateContentConfig(
        system_instruction="answer within 200 words"
    )
)