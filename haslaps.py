import json
import argparse

# Set up argument parser
parser = argparse.ArgumentParser(description="Filter servers from a JSON file where haslaps is false.")
parser.add_argument("-f", "--file", required=True, help="Path to the JSON file")
args = parser.parse_args()

try:
    with open(args.file, 'r', encoding='utf-8-sig') as file:
        data = json.load(file)

    # Access the "data" array
    items = data.get("data", [])

    # Filter for entries where haslaps is false
    filtered_data = []
    for item in items:
        properties = item.get("Properties", {})
        if not properties.get("haslaps", True):  # Default to True if haslaps is missing
            filtered_data.append({
                "name": properties.get("name", "Unknown"),
                "haslaps": properties.get("haslaps", False)
            })

    # Display the results
    print(f" ")
    if filtered_data:
        for item in filtered_data:
            print(f"[+] Name: {item['name']} [-] Status: {item['haslaps']}")
    else:
        print("No servers with haslaps: false found.")

except FileNotFoundError:
    print(f"Error: The file {args.file} was not found.")
except json.JSONDecodeError as e:
    print(f"Error: The file {args.file} contains invalid JSON at position {e.pos}: {e}")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
