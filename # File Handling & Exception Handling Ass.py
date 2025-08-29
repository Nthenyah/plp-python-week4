# File Handling & Exception Handling Assignment
# ---------------------------------------------
# This program will:
# 1. Ask the user for a filename and handle errors if it doesn’t exist or can’t be read.
# 2. Display the original content if valid.
# 3. Ask the user how they want to modify the content (uppercase, lowercase, reverse, etc.).
# 4. Save the modified version in a new file.

def main():
    # Step 1: Ask user for filename
    filename = input("Enter the filename you want to read: ")

    try:
        # Step 2: Try to open and read the file
        with open(filename, "r") as file:
            content = file.read()
            print("\n✅ File opened successfully!\n")
            print("Original File Content:\n")
            print(content)

        # Step 3: Ask the user how to modify the content
        print("\nChoose how you want to modify the content:")
        print("1. Uppercase")
        print("2. Lowercase")
        print("3. Reverse text")
        print("4. Capitalize each word")
        print("5. Replace a word")

        choice = input("Enter your choice (1-5): ")

        modified_content = content  # default

        if choice == "1":
            modified_content = content.upper()
        elif choice == "2":
            modified_content = content.lower()
        elif choice == "3":
            modified_content = content[::-1]
        elif choice == "4":
            modified_content = content.title()
        elif choice == "5":
            old_word = input("Enter the word you want to replace: ")
            new_word = input("Enter the new word: ")
            modified_content = content.replace(old_word, new_word)
        else:
            print("⚠️ Invalid choice! Saving original content instead.")

        # Step 4: Write the modified content into a new file
        new_filename = "modified_" + filename
        with open(new_filename, "w") as file:
            file.write(modified_content)

        print(f"\n🎉 Modified content has been saved into '{new_filename}'")

    # Step 5: Handle possible errors
    except FileNotFoundError:
        print("⚠️ Error: The file does not exist. Please check the filename and try again.")
    except PermissionError:
        print("⚠️ Error: You don’t have permission to access this file.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")


# Run the program
if __name__ == "__main__":
    main()