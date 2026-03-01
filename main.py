import os
import sys
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt,model_name
from call_function import available_functions,call_function

def main():
	load_dotenv()
	api_key = os.environ.get("GEMINI_API_KEY")
	if api_key == None:
		raise RuntimeError("couldn't fetch API key.")
	client = genai.Client(api_key=api_key)

	# get the command-line arguments
	parser = argparse.ArgumentParser(description="Chatbot")
	parser.add_argument("user_prompt", type=str, help="User prompt")
	parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
	args = parser.parse_args()
	messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

	# now do something with the AI
	response = client.models.generate_content(model=model_name,
		contents=messages,
		config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt, temperature=0))
	metadata = response.usage_metadata
	if metadata is not None:
		if args.verbose:
			print(f"User prompt: {args.user_prompt}")
			print(f"Prompt tokens: {metadata.prompt_token_count}")
			print(f"Response tokens: {metadata.candidates_token_count}")
	else:
		print("warning: no usage metadata", file=sys.stderr)
	if response.function_calls is None:
		print(response.text)
	else:
		function_calls = response.function_calls
		function_results = []
		for function_call in function_calls:
			# print(f"Calling function: {function_call.name}({function_call.args})")
			function_call_result = call_function(function_call, args.verbose)
			if function_call_result.parts is None:
				raise Exception("Error: No parts found")
			parts_is_parts = function_call_result.parts
			if parts_is_parts[0].function_response is None:
				raise Exception("Error: No function response")
			function_response = parts_is_parts[0].function_response
			if function_response.response is None:
				raise Exception("Error: function response has no response")
			function_results.append(parts_is_parts[0])
			if args.verbose:
				print(f"-> {parts_is_parts[0].function_response.response}")

if __name__ == "__main__":
	main()
