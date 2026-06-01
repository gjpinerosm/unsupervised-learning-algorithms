import os

def create_python_skeleton(project_name):
    # Core standard directory template map
    structure = {
        f"{project_name}": {
            "src": {
                project_name: ["__init__.py", "main.py", "utils.py"],
            },
            "tests": ["__init__.py", "test_main.py"],
            ".": ["README.md", "requirements.txt", "pyproject.toml", ".gitignore"]
        }
    }

    def build_tree(base_path, tree):
        for name, contents in tree.items():
            current_path = os.path.join(base_path, name) if name != "." else base_path
            
            # Create directories
            if name != ".":
                os.makedirs(current_path, exist_ok=True)
            
            # Create nested items
            if isinstance(contents, dict):
                build_tree(current_path, contents)
            elif isinstance(contents, list):
                for file_name in contents:
                    file_path = os.path.join(current_path, file_name)
                    if not os.path.exists(file_path):
                        with open(file_path, "w", encoding="utf-8") as f:
                            # Add standard template headers
                            if file_name.endswith(".md"):
                                f.write(f"# {project_name.title()}\n\nProject initialization.")
                            elif file_name == "pyproject.toml":
                                f.write("[build-system]\nrequires = [\"setuptools\"]\nbuild-backend = \"setuptools.build_meta\"")
                            else:
                                f.write("") # Blank placeholder

    build_tree(os.getcwd(), structure)
    print(f"✅ Successfully initialized '{project_name}' workspace skeleton!")

if __name__ == "__main__":
    name_input = input("Enter your new Python project name: ").strip().lower().replace(" ", "_")
    if name_input:
        create_python_skeleton(name_input)
