import re
import sys
import argparse

def perform_grep(pattern, file_name, invert_flag):
    """
    Searches a file line by line for a given regex pattern
    and prints lines that match (or don't match if invert_flag is True).
    """
    try:
        with open(file_name, 'r') as file:
            for line in file:
                match_found = bool(re.search(pattern, line))
                
                # This logic handles both normal and inverted search
                if match_found != invert_flag:
                    print(line.strip())
                
    except FileNotFoundError:
        sys.exit(f"Error: File not found: {file_name}")
    except Exception as e:
        sys.exit(f"An error occurred: {e}")


def argumen_parser():
    """
    Sets up the argument parser, parses the command-line arguments,
    and calls the main grep function.
    """
    parser = argparse.ArgumentParser(description="A Python clone of grep. Searches for a pattern in a file.")

    # Required positional arguments
    parser.add_argument("pattern", help="The pattern to search for")
    parser.add_argument("filename", help="The file to search in")
    
    # Optional flag for inverting the search
    parser.add_argument("-v", "--invert-match", 
                    action="store_true", 
                    dest="invert", 
                    default=False, 
                    help="Invert the match, printing non-matching lines")
    
    # Parse args and run the main function
    args = parser.parse_args()
    perform_grep(args.pattern, args.filename, args.invert)


if __name__ == "__main__":
    argumen_parser()
