def read_and_write_file(input_filename, output_filename):
    try:
        with open(input_filename, 'r') as input_file:
            content = input_file.read()
            modified_content = content.upper()  # modify the content

        with open(output_filename, 'w') as output_file:
            output_file.write(modified_content)

        print(f"File '{input_filename}' read and modified content written to '{output_filename}'")

def read_file_with_error_handling():
    filename = input("Enter a filename: ")

    try:
        with open(filename, 'r') as file:
            content = file.read()
            print(content)

    except FileNotFoundError:
        print(f"Error: File '{filename}' not found")
    except PermissionError:
        print(f"Error: Permission denied to read file '{filename}'")
    except Exception as e:
        print(f"An error occurred: {e}")


