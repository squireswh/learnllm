# test_get_file_content.py

from functions.get_file_content import get_file_content

def main():
	# look for this string at the end of the returned file contents
	test_text = "characters]"

	# try to get the file's contents
	result = get_file_content("calculator", "lorem.txt")
	if not result.startswith("Error:"):
		if result.casefold().endswith(test_text):
			print("file contents truncated")
		else:
			print("file contents got truncated")
	else:
		print(f"error reading file: {result}")
	print(f"{get_file_content("calculator", "main.py")}")
	print(f"{get_file_content("calculator", "pkg/calculator.py")}")
	print(f"{get_file_content("calculator", "/bin/cat")}")
	print(f"{get_file_content("calculator", "pkg/does_not_exist.py")}")

if __name__ == "__main__":
    main()
