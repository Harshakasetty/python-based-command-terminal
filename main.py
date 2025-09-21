# main.py
import os
import shutil
import psutil  # for CPU & memory monitoring (optional)

def run_terminal():
    print("✅ Welcome to Python Terminal! Type 'help' for commands. Type 'exit' to quit.\n")

    while True:
        try:
            # show current working directory in prompt
            cmd = input(f"{os.getcwd()} $ ")

            # exit command
            if cmd.strip() in ["exit", "quit"]:
                print("Exiting terminal...")
                break

            # process command
            process_command(cmd)

        except KeyboardInterrupt:
            print("\nUse 'exit' to quit the terminal.")
        except Exception as e:
            print(f"Error: {e}")

def process_command(cmd):
    parts = cmd.strip().split()
    if not parts:
        return

    command = parts[0]
    args = parts[1:]

    if command == "pwd":
        print(os.getcwd())

    elif command == "ls":
        path = args[0] if args else "."
        try:
            for f in os.listdir(path):
                print(f)
        except FileNotFoundError:
            print(f"No such directory: {path}")

    elif command == "cd":
        if args:
            try:
                os.chdir(args[0])
            except FileNotFoundError:
                print(f"No such directory: {args[0]}")
        else:
            os.chdir(os.path.expanduser("~"))

    elif command == "mkdir":
        for folder in args:
            try:
                os.mkdir(folder)
                print(f"Folder created: {folder}")
            except FileExistsError:
                print(f"Folder already exists: {folder}")

    elif command == "rm":
        for target in args:
            if os.path.isfile(target):
                try:
                    os.remove(target)
                    print(f"Removed file: {target}")
                except PermissionError:
                    print(f"Permission denied: {target}")
            elif os.path.isdir(target):
                try:
                    shutil.rmtree(target)
                    print(f"Removed directory: {target}")
                except PermissionError:
                    print(f"Permission denied: {target}. Close any program using it or check permissions.")
            else:
                print(f"No such file or directory: {target}")

    elif command == "cpu":
        print(f"CPU Usage: {psutil.cpu_percent()}%")

    elif command == "mem":
        mem = psutil.virtual_memory()
        print(f"Memory Usage: {mem.percent}%")

    elif command == "help":
        print("""
Available commands:
  pwd             - print current directory
  ls [path]       - list files in directory
  cd [path]       - change directory
  mkdir <name>    - create directory
  rm <target>     - remove file/directory
  cpu             - show CPU usage
  mem             - show Memory usage
  exit            - quit terminal
""")

    else:
        print(f"Command not found: {command}")

if __name__ == "__main__":
    run_terminal()
