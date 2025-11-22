import os # used to work with env variables,file paths ,it is a inbuilt module no need to pip install
"""
Loads all key=value pairs from the .env file.
After this line, all variables in .env become available using os.getenv().
"""
from dotenv import load_dotenv 
load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY") # os.getenv() to access .env values


