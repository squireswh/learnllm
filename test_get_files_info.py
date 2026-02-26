# test_get_files_info.py

from functions.get_files_info import get_files_info

def main():
	print(f"{get_files_info("calculator", ".")}")
	print(f"{get_files_info("calculator", "pkg")}")
	print(f"{get_files_info("calculator", "/bin")}")
	print(f"{get_files_info("calculator", "../")}")

if __name__ == "__main__":
    main()
