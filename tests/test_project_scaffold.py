from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]


def test_required_project_files_exist():
    required_files = [
        "README.md",
        "AGENTS.md",
        "AI_GUIDELINES.md",
        "PROJECT_STATUS.md",
        "TODO.md",
        "Memory_Bank.md",
        ".gitignore",
        "requirements.txt",
        ".env.example",
        ".github/workflows/ci.yml",
    ]

    missing_files = [
        file_path
        for file_path in required_files
        if not (PROJECT_ROOT / file_path).is_file()
    ]

    assert missing_files == []


def test_required_project_directories_exist():
    required_directories = [
        "docs",
        "src",
        "tests",
        "config",
        "data/raw",
        "data/processed",
        "outputs",
        "logs",
        ".github/workflows",
    ]

    missing_directories = [
        directory_path
        for directory_path in required_directories
        if not (PROJECT_ROOT / directory_path).is_dir()
    ]

    assert missing_directories == []
