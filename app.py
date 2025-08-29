def file_modifier():
    """
    Program that reads a file, modifies its content, and writes to a new file
    with comprehensive error handling.
    """
    
    # Get filename from user
    filename = input("Enter the filename to read: ").strip()
    
    try:
        # Try to open and read the file
        with open(filename, 'r', encoding='utf-8') as file:
            content = file.read()
        
        print(f"✅ Successfully read '{filename}'")
        
        # Modify the content (example: convert to uppercase and add line numbers)
        modified_content = modify_content(content)
        
        # Get output filename
        output_filename = input("Enter the output filename: ").strip()
        
        # Write modified content to new file
        try:
            with open(output_filename, 'w', encoding='utf-8') as output_file:
                output_file.write(modified_content)
            
            print(f"✅ Successfully wrote modified content to '{output_filename}'")
            print(f"📊 Original file size: {len(content)} characters")
            print(f"📊 Modified file size: {len(modified_content)} characters")
            
        except PermissionError:
            print(f"❌ Error: Permission denied to write to '{output_filename}'")
        except IsADirectoryError:
            print(f"❌ Error: '{output_filename}' is a directory, not a file")
        except OSError as e:
            print(f"❌ Error writing to file: {e}")
    
    except FileNotFoundError:
        print(f"❌ Error: The file '{filename}' was not found.")
        print("💡 Please check the filename and try again.")
    
    except PermissionError:
        print(f"❌ Error: Permission denied to read '{filename}'")
    
    except UnicodeDecodeError:
        print(f"❌ Error: Cannot decode the file '{filename}'. It might be a binary file.")
    
    except IsADirectoryError:
        print(f"❌ Error: '{filename}' is a directory, not a file.")
    
    except OSError as e:
        print(f"❌ Operating system error: {e}")
    
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

def modify_content(content):
    """
    Modify the file content according to specific rules.
    This example converts text to uppercase and adds line numbers.
    """
    if not content:
        return "File was empty."
    
    lines = content.split('\n')
    modified_lines = []
    
    for i, line in enumerate(lines, 1):
        # Add line number and convert to uppercase
        modified_line = f"Line {i}: {line.upper()}"
        modified_lines.append(modified_line)
    
    return '\n'.join(modified_lines)

def alternative_modify_content(content):
    """
    Alternative modification function that removes extra spaces
    and capitalizes the first letter of each line.
    """
    lines = content.split('\n')
    modified_lines = []
    
    for line in lines:
        # Remove extra spaces and capitalize first letter
        cleaned_line = ' '.join(line.split())
        if cleaned_line:
            modified_line = cleaned_line[0].upper() + cleaned_line[1:]
        else:
            modified_line = cleaned_line
        modified_lines.append(modified_line)
    
    return '\n'.join(modified_lines)

# Run the program
if __name__ == "__main__":
    print("📁 File Modifier Program")
    print("=" * 40)
    
    while True:
        file_modifier()
        
        # Ask if user wants to continue
        continue_choice = input("\nDo you want to process another file? (y/n): ").strip().lower()
        if continue_choice not in ['y', 'yes']:
            print("👋 Goodbye!")
            break
        print()