
class ResumeExtractionError(Exception):
    """"base class exception when resume extraction fails"""

class LLMClientError(ResumeExtractionError):
    """"Error while communicating with the client"""

class LLMTimeoutError(LLMClientError):
    """Error while timeout occured while gemini request"""

class EmptyInputError(ResumeExtractionError):
    """invoked when invalid or null input for processing"""

class PDFReadError(ResumeExtractionError):
    """"invoked when read error occures"""

class InvalidFileError(ResumeExtractionError):
    """invoked when invalid file is uploaded """

class InvalidResponseError(ResumeExtractionError):
    """invoked when an gemini provied an invalid response"""

class ResponseValidationError(ResumeExtractionError):
    """JSON response cdoes not match the pydantic schema"""