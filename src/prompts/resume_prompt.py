#this file loads thr prompt from the jinja template 
#for example 
# resume text -> jinja template -> rendered prompt 
# this helps that no direct prompt is given to the client file 
from pathlib import Path
from jinja2 import Environment , FileSystemLoader

class ResumePrompt :
    """this loades the jinja template from the template"""
    def  __init__(self):
        template_dir = Path(__file__).resolve().parent / "templates"

        
        #loades the jinja templates 
        self.env = Environment(
            loader = FileSystemLoader(template_dir),
            #disable the html escaping used whrn the plain - text prompts sent to an llm 
            autoescape = False 
        )

    def build_resume_prompt(self , resume_text : str) -> str:
        #takes extracted text from resume_text
        template = self.env.get_template(
            "resume.extraction.j2"
        )
        rendered_prompt = template.render(
            resume_text = resume_text
        )
        return rendered_prompt