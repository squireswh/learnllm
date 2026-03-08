# run_python_file.py

import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="runs a specified python file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File to run",
            ),
            "args": types.Schema(
            	type=types.Type.ARRAY,
            	items=types.Schema(
            		type=types.Type.STRING,
            		),
            	description="arguments to python file being run"),
        },
    ),
)


def run_python_file(working_directory, file_path, args=None):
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
			if os.path.isfile(full_path):
				if file_path.endswith(".py"):
					print(f"Running {file_path}")
					command = ["python", full_path]
					if not args==None:
						command.extend(args)
					completed_cmd = subprocess.run(command, cwd=abs_path, capture_output=True, text=True, timeout=30)
					ret_code = completed_cmd.returncode
					out_buf = []
					my_stdout = completed_cmd.stdout
					my_stderr = completed_cmd.stderr

					# put this here so the 'Process exited...' message prints first!
					if not ret_code == 0:
						out_buf.append(f"Process exited with code {ret_code}")
					if my_stdout or my_stderr:
						if len(my_stdout) > 0:
							out_buf.append(f"STDOUT:\n{my_stdout}")
						my_stderr = completed_cmd.stderr
						if len(my_stderr) > 0:
							out_buf.append(f"STDERR:\n{my_stderr}")
					else:
						out_buf.append("No output produced")

					# Now join it all together...
					result = "\n".join(out_buf)
				else:
					result = f'Error: "{file_path}" is not a Python file'
			else:
				result = f'Error: "{file_path}" does not exist or is not a regular file'
		else:
			result = f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

	except BaseException as e:
		result = f"Error: executing Python file {e}"

	finally:
		return result

