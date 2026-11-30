#import the llmclient class to communicate with gemini
from src.llm_client.client import LLMClient

#import the function from resume-prompt that taakes the js prompt and build the prompt 
from src.prompts.resume_prompt import ResumePrompt

#import the function that validate thr gemini response json
from src.validators.response_validator import ResponseValidator

#import the pydantic schema model 
from src.schemas.resume_schema import ResumeSchema

from src.llm_client.exception import (EmptyInputError)

class ResumeExtractionService:
    def __init__(self , client:LLMClient):
        #store the client in an instace so that it can be reusable 
        self.client = client 
        self.prompt_builder = ResumePrompt()
    def extract(self , resume_text:str) -> ResumeSchema:
     #validate the schema that it should not be empty
     #check weather the schema is empty 
     if not resume_text or not resume_text.strip():
        raise EmptyInputError("resume text cannot be empty")
     prompt = self.prompt_builder.build_resume_prompt(resume_text)
     response = self.client.generate(prompt)
     validate_resume = ResponseValidator.validate(response)

     return validate_resume

