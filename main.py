def file_read_write():
    # Ask the user for a file name
    filename = input("Enter the name of the file to read: ")

    try:
        # Open and read the file
        with open(filename, "r") as infile:
            content = infile.read()

        # Modify the content (example: convert to uppercase)
        modified_content = content.upper()

        # Write the modified content to a new file
        with open("output.txt", "w") as outfile:
            outfile.write(modified_content)

        print("File processed successfully. Modified content saved in 'output.txt'.")

    except FileNotFoundError:
        print("Error: The file you entered does not exist.")
    except PermissionError:
        print("Error: You don't have permission to read this file.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


# Run the function
file_read_write()
