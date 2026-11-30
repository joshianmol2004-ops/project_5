
from pathlib import Path

PROJECT_DIR = Path(__file__).parent

def test_project_structure():
    required_paths = [
        "src",
        "dashboard",
        "data",
        "models",
        "reports",
        "Dockerfile",
        "README.md",
        "requirements.txt"
    ]

    for path in required_paths:
        assert (PROJECT_DIR / path).exists(), f"Missing: {path}"

def test_workflow_exists():
    workflow = PROJECT_DIR / ".github" / "workflows" / "tests.yml"
    assert workflow.exists()
