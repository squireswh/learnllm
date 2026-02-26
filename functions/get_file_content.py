# get_file_content.py

import os
from config import FILE_SIZE_LIMIT

def get_file_content(working_directory, file_path):
	result = ""
	try:
		# get an absolute path from the working directory
		abs_path = os.path.abspath(working_directory)
		# print(f"abs_path: {abs_path}")

		# appends 'file_path' to the base path
		full_path = os.path.normpath(os.path.join(abs_path, file_path))
		# print(f"full_path: {full_path}")

		# see if the target directory is inside the full path
		valid_target_dir = os.path.commonpath([abs_path, full_path]) == abs_path

		# make sure we have a directory, not a file (we can't iterate over a file)
		# if os.path.isdir(directory):
		if not os.path.isdir(full_path):
			if valid_target_dir:
				file = open(full_path, "r")
				contents = file.read(FILE_SIZE_LIMIT)
				if file.read(1):
					contents += f'[...File "{file_path}" truncated at {FILE_SIZE_LIMIT} characters]'
				result = contents
			else:
				result = f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

		else:
			result = f'Error: File not found or is not a regular file: "{file_path}"'

	except FileNotFoundError:
		result = f"Error: file {full_path} not found"

	except BaseException as e:
		result = f"Error: {e}"

	finally:
		if 'file' in locals() and not file.closed:
			file.close()
		return result

