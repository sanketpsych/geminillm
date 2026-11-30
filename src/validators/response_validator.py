#this file validate the json response taht we get from the gemini
#match the resumeschema and json response 

import json
from pydantic import ValidationError
from src.schemas.resume_schema import ResumeSchema

class ResponseValidator:
    @staticmethod
    def validate(response_text : str) -> ResumeSchema:
        #checks the json response 
        try:
            response_data =json.loads(response_text)
        except json.JSONDecodeError as exc:
            raise ValueError( "gemini returned invalid json") from exc

        #validate now using pydantic schema 
        try:
            validated_response = ResumeSchema(**response_data)
            return validated_response
        except ValidationError as exc:
            raise ValidationError.from_exception_data(
                title="resumeschema validation failed",
                line_errors= exc.errors()
            )
