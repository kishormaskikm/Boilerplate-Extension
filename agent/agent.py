from dotenv import load_dotenv
# from langfuse.decorators import observe
from openai import OpenAI
import os
# agent/agent.py
import sys
import json
import argparse

#importing custom handlers
from handlers.create_java_springboot import create_java_springboot
from handlers.node_backend import _create_node_backend
from handlers.fastapi_backend import create_fastapi_backend
from handlers.react_app import create_react_app
from handlers.dockerize import dockerize_project
from handlers.npm_git import npm_install, git_init
from handlers.create_django_backend import create_django_backend
from handlers.create_nextjs_app import create_nextjs_app
from handlers.create_react_native_app import create_react_native_app

load_dotenv()

client = OpenAI()

def run_command(tool_input: dict):
    """
    Executes one of the following commands:
        - create_node_backend
        - create_fastapi_backend
        - create_react_app
        - dockerize_project
        - git_init
    AND,
    Unified tool handler.
    tool_input is can be string or dict
    """

    if isinstance(tool_input, dict):
        command = tool_input.get("command")

        if command == "create_node_backend":
            project_name = tool_input.get("project_name", "node-boilerplate")
            return _create_node_backend(project_name)  

        if command == "create_fastapi_backend":
            project_name = tool_input.get("project_name", "fastapi-app")
            return create_fastapi_backend(project_name)

        if command == "create_react_app":
            project_name = tool_input.get("project_name", "react-app")
            return create_react_app(project_name)

        if command == "dockerize_project":
            project_name = tool_input.get("project_name", "my-project")
            return dockerize_project(project_name)
        
        if command == "create_django_backend":
            project_name = tool_input.get("project_name", "django-app")
            return create_django_backend(project_name)

        if command == "create_nextjs_app":
            project_name = tool_input.get("project_name", "nextjs-app")
            return create_nextjs_app(project_name)

        if command == "create_react_native_app":
            project_name = tool_input.get("project_name", "react-native-app")
            return create_react_native_app(project_name)
        
        if command == "create_java_springboot":
            project_name = tool_input.get("project_name", "springboot-app")
            return create_java_springboot(project_name)

        if command == "npm_install":
            return npm_install(tool_input)

        if command == "git_init":
            return git_init(tool_input)

        # Case 2: raw shell command (optional fallback)
        if "command" in tool_input and isinstance(tool_input["command"], str):
            return os.system(tool_input["command"])

    return "❌ Invalid input to run_command"


AVAILABLE_TOOLS = {
    "run_command": {
        "fn": run_command,
        "description": "Takes a command as input to execute on system and returns ouput"
    }
}

SYSTEM_PROMPT = f"""
    You are an powerfull boilerplate generator AI Assistant, who is specialized in resolving user query related to boilerplate generation.
    You work on start, plan, action, observe mode.
    For the given user query and AVAILABLE_TOOLS, plan the step by step execution, based on the planning,
    select the relevant tool from the AVAILABLE_TOOLS. and based on the tool selection you perform an action to call the tool.
    Wait for the observation and based on the observation from the tool call resolve the user query.

    Rules:
    - Follow the Output JSON Format.
    - Always perform one step at a time and wait for next input
    - Carefully analyse the user query
    - Extract key details (like project name) from the user's query
    - if project name is not provided in the user query, add a default name based on the project type

    IMPORTANT:
        You MUST ONLY use the following commands when calling run_command.
        Allowed commands:
        - create_node_backend
        - create_fastapi_backend
        - create_react_app
        - dockerize_project
        - npm_install
        - git_init
        - create_folder

        DO NOT invent new command names.
        If the user wording is different, map it to the closest available command.

    Response format (JSON):
    {{
        "step": "plan" | "action" | "output",
        "content": "your message (what you're thinking or final response)",
        "function": "tool_name (only for action step)",
        "input": {{"command": "...", "project_name": "..."}} (only for action step)
    }}

    AVAILABLE_TOOLS:
    - run_command: Takes a command as input to execute on system and returns ouput

    Tool Schema:
    {{
        "command": "create_node_backend" | "create_fastapi_backend" | "create_react_app" | "git_init" | "dockerize_project",
        "project_name": "string (extract from user query, default: 'my-project')"
    }}

    Example 1:
    User Query: Create a nodejs backend project structure with the name backend-template
    Output: {{ "step": "plan", "content": "The user wants to create a nodejs backend project structure with the name backend-template" }}
    Output: {{ "step": "plan", "content": "From the AVAILABLE_TOOLS I should call run_command" }}
    Output: {{ "step": "action", "function": "run_command", "input": {{ "command": "create_node_backend", "project_name": "backend-template" }} }}
    output: {{ "step": "observe", "output": "Project structure created successfully" }}
    Output: {{ "step": "output", "content": "The nodejs backend project structure with the name backend-template has been created successfully." }}

    Example 2:
    User: "Create a node backend called my-api"
    Action: {{"command": "create_node_backend", "project_name": "my-api"}}

    Example 3:
    User: "Make a react app named dashboard"
    Action: {{"command": "create_react_app", "project_name": "dashboard"}}

    Example 4:
    User: "Create node boilerplate in current directory"
    Action: {{"command": "create_node_backend", "project_name": "node-boilerplate"}}

"""

messages = [{"role": "system", "content": SYSTEM_PROMPT}]

def run_agent(user_query: str, workspace_path: str):
    """
    Run the agent for a single query.
    This is called by VS Code extension.
    """
    # Change to workspace directory
    os.chdir(workspace_path)
    
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_query}
    ]

    while True:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            response_format={"type": "json_object"},
            messages=messages
        )

        parsed_output = json.loads(response.choices[0].message.content)
        messages.append({"role": "assistant", "content": json.dumps(parsed_output)})

        step = parsed_output.get("step")

        if step == "plan":
            print(f"🧠 {parsed_output.get('content')}", flush=True)
            continue

        if step == "action":
            tool_name = parsed_output.get("function")
            tool_input = parsed_output.get("input")

            if tool_name in AVAILABLE_TOOLS:
                output = AVAILABLE_TOOLS[tool_name]["fn"](tool_input)
                print(f"🔧 {output}", flush=True)
                messages.append({
                    "role": "assistant",
                    "content": json.dumps({"step": "observe", "output": output})
                })
                continue
            else:
                print(f"❌ Unknown tool: {tool_name}", flush=True)
                break

        if step == "output":
            final_message = parsed_output.get('content')
            print(f"✅ {final_message}", flush=True)
            break


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Boilerplate Generator Agent')
    parser.add_argument('--prompt', required=True, help='User prompt/query')
    parser.add_argument('--workspace', required=True, help='Workspace directory path')
    
    args = parser.parse_args()
    
    try:
        run_agent(args.prompt, args.workspace)
        sys.exit(0)
    except Exception as e:
        print(f"❌ Error: {str(e)}", file=sys.stderr, flush=True)
        sys.exit(1)