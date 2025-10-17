def read_system_log(log_path="system.log"):
    """Read and display contents of a system log file."""
    try:
        with open(log_path, "r", encoding="utf-8") as file:
            for line in file:
                print(f"log: {line}")
    except FileNotFoundError:
        print(f"Error: Log file '{log_path}' not found.")
    except PermissionError:
        print(f"Error: Permission denied to read '{log_path}'.")


read_system_log()
