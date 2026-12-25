import os
from pathlib import Path

CAREERMATE_HOME = Path(
    os.getenv("CAREERMATE_HOME", Path.home() / ".careermate")
)

PROFILE_PATH = CAREERMATE_HOME / "profile.json"
CAREERMATE_HOME.mkdir(parents=True,exist_ok=True)