import os

def dockerize_project(project_name: str):
    path = os.path.join(os.getcwd(), project_name)

    dockerfile = """\
FROM node:18
WORKDIR /app
COPY . .
RUN npm install
CMD ["npm", "start"]
"""

    with open(os.path.join(path, "Dockerfile"), "w") as f:
        f.write(dockerfile)

    return "✅ Dockerfile added"