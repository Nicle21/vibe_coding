def load_data(file_path):
    """Load data from a given file path."""
    with open(file_path, 'r') as file:
        return file.read()

def save_data(file_path, data):
    """Save data to a given file path."""
    with open(file_path, 'w') as file:
        file.write(data)

def format_string(s):
    """Format a string by stripping whitespace and converting to lowercase."""
    return s.strip().lower()

def generate_id(prefix, counter):
    """Generate a unique ID based on a prefix and a counter."""
    return f"{prefix}_{counter}"