
import google.generativeai as genai #It is a py lib used to interact with gemini models
from config import GEMINI_API_KEY 
"""
configure the library
It tells use this api key for all request
"""
genai.configure(api_key=GEMINI_API_KEY ) 
"""
Load the modal
Creates a Gemini model object you can talk to.
"""
modal=genai.GenerativeModel("gemini-2.5-flash")


def send_prompt_to_gemini(prompt):
    try:
        response= modal.generate_content(prompt) # used to send prompt and return response object
        return {
            "success":True,
            "response":response.text # access object data with .text
        }
    except Exception as e:
        return {
            "success":False,
            "error" :str(e)  # excpetion object to string
           
        }

def send_prompt_json(prompt):
    """
    generation_config is a dictionary used to control how Gemini generates its responses.
    -response_mime_type	  Forces output type (JSON)	    Structured output
    -temperature	       Controls creativity	         >0.7 = creative, <0.3 = strict
    -max_output_tokens     Limit output length           Avoid long responses
    - "max_output_tokens": 200, "temperature": 0.9
    
    -A MIME type tells systems what kind of data is being sent or received.

    Example:"application/json" → JSON data ,"text/html" → HTML web page, "image/png" → PNG image
    
    """
    try:
        response = modal.generate_content(
            prompt,
            generation_config={   # “Return your output as JSON, not normal text.”
                "response_mime_type" : "application/json"

            }

            )
        
    except Exception as e:
        return {
            "success":False,
            "error" :str(e)  # excpetion object to string
           
        }
        




        



