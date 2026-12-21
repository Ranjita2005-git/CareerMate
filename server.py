from mcp.server import MCPServer
from pathlib import Path
import json
import os
import tempfile
import re
from config import PROFILE_PATH
# Create the MCP server
mcp = MCPServer("CareerMate")

SUPPORTED_SKILLS = [
    "Python",
    "Java",
    "JavaScript",
    "C",
    "C++",
    "FastAPI",
    "React",
    "PostgreSQL",
    "MySQL",
    "MongoDB",
    "Git",
    "Docker",
    "REST API",
    "Machine Learning",
    "Deep Learning",
    "NumPy",
    "Pandas",
    "Scikit-learn",
    "AWS",
    "Linux",
    "C#"
]

def extract_skills(job_description:str) -> list[str]:
    # description = job_description.lower()

    extracted_skills = []

    for skill in SUPPORTED_SKILLS:
        pattern = r"(?<!\w)"+ re.escape(skill) + r"(?!\w)"
        if re.search(pattern,job_description,re.IGNORECASE):
            extracted_skills.append(skill)
    return extracted_skills

def match_skills(job_skills:list[str],candidate_skills:list[str]) -> dict:
    matched_skills = []
    missing_skills = []

    candidate_skills_lower = {
        skill.strip().lower()
        for skill in candidate_skills
        if isinstance(skill,str)
    }
    
    for skill in job_skills:
        if skill.strip().lower() in candidate_skills_lower:
            matched_skills.append(skill)
        else:
            missing_skills.append(skill)

    total_skills = len(job_skills)
    match_percent = calculate_match_percentage(len(matched_skills),total_skills)

    return {
        "matched_skills":matched_skills,
        "missing_skills":missing_skills,
        "match_percentage":match_percent
    }
def load_resume_template() -> str:
    template_path = Path(__file__).parent/"resume_template.md"

    with open(template_path,"r",encoding="utf-8") as file:
        return file.read()

def fill_resume_template(profile:dict,relevant_skills:list[str]) -> str:
    template = load_resume_template()

    skills = ", ".join(relevant_skills)
    projects = "\n".join (f"- {project}" for project in profile["projects"]
                            if project.strip())
    if projects:
        projects = f"## Projects\n{projects}"

    experience = profile["experience"].strip()
    if experience:
        experience = f"## Experience\n{experience}"
    resume = template.format(
        name = profile["name"],
        education = profile["education"],
        skills = skills,
        experience = experience,
        projects = projects
    )

    return resume


@mcp.tool()
def match_profile_to_job(job_description:str) -> dict:
    if not job_description.strip():
        return{
            "status":"error",
            "message":"job description cannot be empty."
        }
    job_skills = extract_skills(job_description)
    if not job_skills:
        return {
            "status":"no_skills_found",
            "message":"No supported skills were found in the job description.",
            "job_skills":[]
        }
    try:
        profile = get_candidate_profile()
        validation_result = validate_profile(profile)

        if not validation_result["valid"]:
            return{
                "status":"error",
                "message":"Invalid candidate profile.",
                "errors":validation_result["errors"]
            }
        candidate_skills = profile["skills"]
    except(ValueError,KeyError) as err:
        return{
            "status":"error",
            "message":str(err)
        }

    matched_skills = match_skills(job_skills,candidate_skills)

    return{
        "status":"success",
        "job_skills":job_skills,
        **matched_skills
    }

@mcp.tool()
def generate_resume(job_description:str) -> dict:
    matching_result = match_profile_to_job(job_description)

    if matching_result["status"] != "success":
        return matching_result

    try:
        profile = get_candidate_profile()
        relevant_skills = matching_result["matched_skills"]

        resume = fill_resume_template(profile,relevant_skills)

        return{
            "status":"success",
            "resume":resume,
            "relevant_skills":relevant_skills,
            "missing_skills":matching_result["missing_skills"]

        }
    except(ValueError,OSError,KeyError) as err:
        return{
            "status":"error",
            "message":str(err)
        }


@mcp.tool()
def analyze_job_description(job_description:str) -> dict:
    if not job_description.strip():
        return{
            "status":"error",
            "message":"job description cannot be empty."

        }
    extracted_skills = extract_skills(job_description)
    return{
        "status":"success",
        "message":"skills are extracted.",
        "required_skills":extracted_skills,
        "total_skills_found":len(extracted_skills)
    }


@mcp.tool()
def calculate_match_percentage(
    matched_skills: int,
    total_skills: int
) -> float:
    """
    Calculate the percentage of job skills matched by a candidate.
    """
    if matched_skills < 0 or total_skills < 0:
        raise ValueError("Skill counts cannot be negative.")

    if matched_skills > total_skills:
        raise ValueError("Matched skills cannot exceed total skills.")

    if total_skills == 0:
        return 0.0

    percentage = (matched_skills / total_skills) * 100

    return round(percentage, 2)

@mcp.tool()
def init_profile(name:str,education:str) -> dict:
    if PROFILE_PATH.exists():
        return{
            "message":"profile already exists",
            "status":"already_exists"
        }
    profile_data = {
        "name":name,
        "education":education,
        "skills":[],
        "experience":"",
        "projects":[]
    }
    validation_result = validate_profile(profile_data)
    if not validation_result["valid"]:
        return{
            "status":"error",
            "message":"Profile validation failed",
            "errors":validation_result["errors"]
        }

    with open (PROFILE_PATH,"w",encoding="utf-8") as file:
        json.dump(profile_data,file,indent=4)

    return{
        "status":"success",
        "message":"profile created successfully",
        "profile":profile_data
    }

@mcp.tool()
def validate_profile(profile:dict) -> dict:
    errors=[]

    req_fields = {
    "name": str,
    "education": str,
    "experience": str,
    "skills": list,
    "projects": list
    }
    for field, expected_type in req_fields.items():

        if field not in profile:
            errors.append(f"missing required field:{field}")
            continue

        value = profile[field]

        if not isinstance(value, expected_type):
            errors.append(f"{field} must be a {expected_type.__name__}")
            continue

        if expected_type == str:
            if field in ("name", "education") and not value.strip():
                errors.append(f"{field} must be a non-empty string.")

        elif expected_type == list:
            if not all(isinstance(item,str) for item in value):
                errors.append(f"All items in {field} must be a string.")

    return{
            "valid":len(errors) == 0,
            "errors":errors
    }

@mcp.tool()
def update_profile(name:str | None = None,
                   education:str| None = None,
                   experience:str| None = None,
                   skills:list[str]| None = None,
                   projects:list[str]| None = None)->dict:
    if not PROFILE_PATH.exists():
        return{
            "status":"error",
            "message":"profile does not exist.First initialize it."
        }
    try:
        with open(PROFILE_PATH,"r",encoding="utf-8") as file:
            profile_data = json.load(file)
    except json.JSONDecodeError:
        return{
            "status":"error",
            "message":"invalid json"
        }
    updates = {
        "name": name,
        "education":education,
        "experience":experience,
        "skills":skills,
        "projects":projects
    }

    for field,value in updates.items():
        if value is not None:
            profile_data[field] = value
    validation_res = validate_profile(profile_data)
    if not validation_res["valid"]:
        return{
            "status":"error",
            "message":"profile validation failed",
            "errors":validation_res["errors"]
        }
    temp_path = None
    try:
        with tempfile.NamedTemporaryFile(mode="w",
                                         encoding="utf-8",
                                         dir=PROFILE_PATH.parent,
                                         delete=False) as temp_file:
            temp_path = temp_file.name
            json.dump(profile_data,temp_file,indent=4)
            temp_file.flush()
            os.fsync(temp_file.fileno())
        os.replace(temp_path,PROFILE_PATH)
    except OSError as error:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)
        return {
            "status":"error",
            "message":f"Could not update profile:{error}"
        }
    return{
        "status":"success",
        "message":"profile updated successfully",
        "profile":profile_data
    }

# Register our first MCP Resource
@mcp.resource("profile://candidate", mime_type="application/json")
def get_candidate_profile() -> dict:
    try:
        with open(PROFILE_PATH,"r",encoding="utf-8") as file:
           profile = json.load(file)
        return profile

    except FileNotFoundError:
       raise ValueError("candidate not found")
    except json.JSONDecodeError:
       raise ValueError("Invalid json format")


@mcp.prompt()
def resume_generation_prompt(job_description: str) -> str:
    """
    Generate instructions for tailoring a resume to a job.
    """

    return f"""
    You are an expert resume assistant.

    Analyze the following job description:

    {job_description}

    Use the candidate's profile as evidence.
    Create a professional, ATS-friendly resume.

    Important:
    - Never invent qualifications or experience.
    - Highlight relevant skills and projects.
    - Use clear, professional language.
    - Identify missing skills honestly.
    """

# Start the MCP server
if __name__ == "__main__":
    mcp.run()
