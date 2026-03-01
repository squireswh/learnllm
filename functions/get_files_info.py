# get_files_info.py

import os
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
	result = ""
	try:
		# get an absolute path from the working directory
		abs_path = os.path.abspath(working_directory)
		# print(f"abs_path: {abs_path}")

		# appends 'directory' to the base path if directory is not '.'
		full_path = os.path.normpath(os.path.join(abs_path, directory))
		# print(f"full_path: {full_path}")

		# see if the target directory is inside the full path
		valid_target_dir = os.path.commonpath([abs_path, full_path]) == abs_path

		# make sure we have a directory, not a file (we can't iterate over a file)
		# if os.path.isdir(directory):
		if os.path.isdir(full_path):
			if valid_target_dir:
				# list the contents
				foo = os.listdir(full_path)
				for item in foo:
					# item should be an element of the list, 'foo'
					meta_data = get_metadata(full_path, item)

					# 'meta_data' is a 3-tuple
					result = result + f"- {meta_data[0]}: file_size={meta_data[2]} bytes, is_dir={meta_data[1]}\n"
			else:
				result = f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

		else:
			result = f'Error: "{directory}" is not a directory'

	except BaseException as e:
		result = f"Error: {e}"

	finally:
		return result

def get_metadata(base_path, item):
	full = os.path.join(base_path, item)
	is_dir = os.path.isdir(full)
	size = os.path.getsize(full)
	return (item, is_dir, size)
