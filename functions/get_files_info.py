import os
from google import genai
from google.genai import types


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)
def get_files_info(working_directory, directory="."):

    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if valid_target_dir == False:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if os.path.isdir(target_dir) == False:
            return f'Error: "{target_dir}" is not a directory'
    
        list_dir = os.listdir(target_dir)
        str_list = []
        for item in list_dir:
            item_path = os.path.join(target_dir, item)
            temp_str = f"- {item}: file_size = {os.path.getsize(item_path)}, is_dir={os.path.isdir(item_path)}"
            str_list.append(temp_str)
        
    
        return "\n".join(str_list)
    except Exception as e :
        return(f"Error: {e}")