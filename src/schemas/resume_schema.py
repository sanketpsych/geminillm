# #this file store the resume schema.
# #what information is to be extracted from resume
# #it controls how informaton should look like 

# #pydantic is used for data validation and basebol is used for strctured data 
# from pydantic import BaseModel , StringConstraints ,  ConfigDict , EmailStr , Field
# from enum import Enum
# from typing import Optional , Annotated

# Phone = Annotated[str, StringConstraints(pattern=r"^\+?[1-9]\d{9,14}$")]

# #class for workexperice 
# class WorkExperience(BaseModel):
#    model_config = ConfigDict(extra="forbid")
#    company : str
#    job_title : str 
#    start_date : str |None = None
#    end_date : str | None = None 
#    responsibilities : list[str] = Field(default_factory=list)


# #class for education 
# class Education(BaseModel):
#    #this tells that only add the information that is staed in resume 
#    #dont invent in new information
#    model_config = ConfigDict(extra = "forbid")
#    degree : str 
#    institution : str 
#    graduation_year : int | None = None
#    cgpa : float | None = None 


# class ExperienceLevel(str , Enum):
#     FRESHER = "fresher" 
#     EXPERIENCED = "experienced"
#     UNKNOWN = "unknown"

# class ResumeSchema(BaseModel):
#    #extra = forbid : dosent allow ay invalid content apart from the document
   
#    is_resume : bool = True 

#    #important fields 
#    name : str | None = Field(default=None, description="candidate full name");
#    phone : list[Phone] = Field(default_factory=list , desc="candidate phoone number" , examples=[[+917786554320]])
#    email : EmailStr | None = Field(default= None , description="candidates email")
#    skills: list[str] = Field(default_factory=list)
#    work_experience: list[WorkExperience] = Field(default_factory=list)
#    education: list[Education] = Field(default_factory=list)
#    experience_level: ExperienceLevel = ExperienceLevel.UNKNOWN

"""Resume schema: defines WHAT is extracted and how each field is validated.

Design rule: the model must never be forced to invent data. Anything not
stated in the resume is null / []. Business rules (e.g. "name is required")
are enforced in the validation/service layer, not by faking values.
"""

from enum import Enum
from typing import Annotated

from pydantic import BaseModel, ConfigDict, EmailStr, Field, StringConstraints

# Regex is applied to EACH phone string (not to the list itself).
Phone = Annotated[str, StringConstraints(pattern=r"^\+?[1-9]\d{9,14}$")]


class ExperienceLevel(str, Enum):
    FRESHER = "fresher"
    EXPERIENCED = "experienced"
    UNKNOWN = "unknown"


class WorkExperience(BaseModel):
    model_config = ConfigDict(extra="forbid")

    company: str
    job_title: str
    start_date: str | None = None
    end_date: str | None = None
    responsibilities: list[str] = Field(default_factory=list)


class Education(BaseModel):
    model_config = ConfigDict(extra="forbid")

    degree: str
    institution: str
    graduation_year: int | None = Field(default=None, ge=1950, le=2035)
    cgpa: float | None = Field(default=None, ge=0, le=10)
    percentage: float | None = Field(default=None, ge=0, le=100)


class ResumeSchema(BaseModel):
    # extra="forbid": unexpected keys from the model fail loudly instead of
    # being silently dropped.
    model_config = ConfigDict(extra="forbid")

    # False when the input is not a resume (recipe, job ad, etc.)
    is_resume: bool = True

    # Optional: null when not stated. No more "Unknown" placeholders.
    name: str | None = Field(default=None, description="Candidate full name")
    phone: list[Phone] = Field(
        default_factory=list,
        description="Phone numbers, digits with optional leading +",
        examples=[["+918989764520"]],
    )
    email: list[EmailStr] | None = Field(default=None, description="Candidate email")

    skills: list[str] = Field(default_factory=list)
    work_experience: list[WorkExperience] = Field(default_factory=list)
    education: list[Education] = Field(default_factory=list)
    experience_level: ExperienceLevel = ExperienceLevel.UNKNOWN