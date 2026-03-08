# write_file.py

import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Opens a file for writing in a specified directory relative to the working directory, writing contents to it",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path", "content"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File to open",
            ),
            "content": types.Schema(
            	type=types.Type.STRING, 
            	description="string to write to file"),
        },
    ),
)

def write_file(working_directory, file_path, content):
	result = ""
	try:
		# get an absolute path from the working directory
		abs_path = os.path.abspath(working_directory)
		# print(f"abs_path: {abs_path}")

		# appends 'file_path' to the base path
		full_path = os.path.abspath(os.path.normpath(os.path.join(abs_path, file_path)))
		# print(f"full_path: {full_path}")

		# see if the target directory is inside the full path
		valid_target_dir = os.path.commonpath([abs_path, full_path]) == abs_path
		if valid_target_dir:
			if not os.path.isdir(full_path):
				# not sure if this is necessary for os.makedirs()?
				just_the_folder = os.path.dirname(full_path)
				# print(f"just_the_folder: {just_the_folder}")

				# os.makedirs(full_path, mode=0o777, exist_ok=True)
				os.makedirs(just_the_folder, mode=0o777, exist_ok=True)
				print(f"Writing to {full_path}")
				with open(full_path, "w") as f:
					f.write(content)
				result = f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
			else:
				result = f'Error: Cannot write to "{file_path}" as it is a directory'
		else:
			result = f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

	except PermissionError:
		result = f"Error: {file_path} is read only."

	except BaseException as e:
		result = f"Error: {e}"

	finally:
		# if 'file' in locals() and not file.closed:
		#	file.close()
		return result

