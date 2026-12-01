"""Fake Gemini responses shared by the tests. No real API calls are made."""

import json

# this is the mock response that we will use instead of calling generate_client() in client.py 
VALID_DICT = {
    "is_resume": True,
    "name": "Priya Sharma",
    "phone": ["+919820011111"],
    "email": ["priya@example.com"],
    "skills": ["Python", "Django", "SQL"],
    "work_experience": [
        {
            "company": "Acme",
            "job_title": "Backend Engineer",
            "start_date": "2019",
            "end_date": None,
            "responsibilities": ["Built APIs"],
        }
    ],
    "education": [
        {
            "degree": "B.Tech",
            "institution": "IIT Bombay",
            "graduation_year": 2018,
            "cgpa": 8.5,
            "percentage": None,
        }
    ],
    "experience_level": "experienced",
}
#convert dict to json 
VALID_JSON = json.dumps(VALID_DICT)

# Valid, but Gemini says the input is not a resume.
NOT_A_RESUME_JSON = json.dumps({"is_resume": False})

# Valid, but almost everything is missing: defaults must apply.
MINIMAL_JSON = json.dumps({"is_resume": True})

#  invalid outputs
NOT_JSON = "Sure! Here is the resume data you asked for."
#handles incomplete and broken json
TRUNCATED_JSON = '{"name": "Priya Sharma", "skills": ["Python"'

INVALID_ENUM_JSON = json.dumps({**VALID_DICT, "experience_level": "wizard"})
EXTRA_FIELD_JSON = json.dumps({**VALID_DICT, "admin": True})
BAD_PHONE_JSON = json.dumps({**VALID_DICT, "phone": ["12ab"]})
BAD_EMAIL_JSON = json.dumps({**VALID_DICT, "email": ["john@@gmail"]})
YEAR_OUT_OF_RANGE_JSON = json.dumps(
    {**VALID_DICT, "education": [{**VALID_DICT["education"][0], "graduation_year": 2087}]}
)

# The exception your ResponseValidator raises for invalid output.
# Replace Exception with that class (for example ResponseValidationError) so the
# tests fail only for the right reason.
VALIDATION_ERROR = Exception