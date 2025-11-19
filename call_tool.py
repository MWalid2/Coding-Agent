from src.tools.get_files_info import get_files_info
from src.tools.get_file_content import get_file_content
from src.tools.run_python_file import run_python_file
from src.tools.write_file import write_file
from google.genai import types

working_directory = "test"
def call_tool(tool_call_part, verbose=False):
    if verbose:
        print(f"Calling tool: {tool_call_part.name}({tool_call_part.args})")
    else:
        print(f" - Calling toll: {tool_call_part.name}")
    result = ""
    if tool_call_part.name == "get_files_info":
        result=get_files_info(working_directory, **tool_call_part.args)

    if tool_call_part.name == "get_file_content":
        result=get_file_content(working_directory, **tool_call_part.args)

    if tool_call_part.name == "run_python_file":
        result=run_python_file(working_directory, **tool_call_part.args)

    if tool_call_part.name == "write_file":
        result=write_file(working_directory, **tool_call_part.args)

    if result =="":
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=tool_call_part.name,
                    response={"error": f"Unknown tool: {tool_call_part.name}"},
                )
            ],
        )
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=tool_call_part.name,
                response={"result": result},
            )
        ],
    )

