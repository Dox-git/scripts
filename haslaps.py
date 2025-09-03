import json

# Specify the path to your JSON file
json_file_path = "servers.json"

try:
    with open(json_file_path, 'r', encoding='utf-8-sig') as file:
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
    if filtered_data:
        for item in filtered_data:
            print(f"[+] Name: {item['name']} [-] Status: {item['haslaps']}")
    else:
        print("No servers with haslaps: false found.")

except FileNotFoundError:
    print(f"Error: The file {json_file_path} was not found.")
except json.JSONDecodeError as e:
    print(f"Error: The file {json_file_path} contains invalid JSON at position {e.pos}: {e}")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
