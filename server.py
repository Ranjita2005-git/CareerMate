
from mcp.server import MCPServer
import json
from pathlib import Path

# Create the MCP server
mcp = MCPServer("CareerForge")

PROFILE_PATH = Path(__file__).parent/"profile.json"
# TEST_PROFILE_PATH = Path(__file__).parent/"test_profile.json"
# Register our first MCP tool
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
def init_profile(name:str,educataion:str) -> dict:
    if PROFILE_PATH.exists():
        return{
            "message":"profile already exists",
            "status":"already_exists"
        }
    profile_data = {
        "name":name,
        "education":educataion,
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
        
        value = profile.get(field)

        if expected_type == str:
            if field in ("name", "education") and not value.strip():
                errors.append(f"{field} must be a non-empty string.")

        elif expected_type == list:
            if not isinstance(value, list):
                errors.append(f"{field} must be a list.")

    return{
            "valid":len(errors) == 0,
            "errors":errors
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
