import os
def create_react_app(project_name: str):
    if not project_name:
        return "❌ project_name required"

    return os.system(f"npm create vite@latest {project_name} -- --template react")