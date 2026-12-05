from source.ConsoleEngine import *
def run_command(command: str) -> None:
    if command.lower() == "exit":
        sys.exit(0)
    elif command.lower() == "clear-host":
        CLEAR()
    elif command.lower() == "get-help":
        os.system("help")
    elif command.lower() == "get-cd":
        writeln(shell.getcd())
    elif command.lower().startswith("cat "):
        if not(os.name == "posix"):
            file = command[4:]
            try:
                with open(file, "r") as f:
                    writeln(f.read())
            except FileNotFoundError:
                writeln(f"{ESC.BRIGHT_RED}File not found: {file}{ESC.RESET}")
        else:
            file = command[4:]
            os.system(f"cat {file}")
    elif command.lower().startswith("cd "):
        path = command[3:]
        try:
            shell.chdr(path)
        except FileNotFoundError:
            writeln(f"{ESC.BRIGHT_RED}Directory not found: {path}{ESC.RESET}")
    
    else:
        os.system(command)
if len(sys.argv) > 1:
    command = " ".join(sys.argv[1:])
    if command.lower() == "--help":
        os.system("help")
    elif command.lower() == "--version":
        writeln("BATCHRC™ ver 2.0")
    elif command.lower() == "--clear":
        CLEAR()
    elif sys.argv[1].lower() == "--run":
        if len(sys.argv) > 2:
            command_to_run = " ".join(sys.argv[2:])
            run_command(command_to_run)
        else:
            writeln(f"{ESC.BRIGHT_RED}Error: No command provided to run.{ESC.RESET}")
    else:
        run_command(command)
    sys.exit(0)
def main():
    if os.name=="nt":
        os.system("title BATCHRC™ ver 2.0")
        
    writeln("BATCHRC™ ver 2.0")
    writeln("Copyright (c) 2026 DungVN21488\n")
    while True:
        command = readline(
            f"{ESC.BRIGHT_GREEN}┌────────"
            f"{ESC.RESET}[{ESC.BRIGHT_GREEN}{os.getlogin()}"
            f"{ESC.YELLOW}@{ESC.BLUE}"
            f"{platform.node()}"
            f"{ESC.CYAN} #\\{shell.getcd()}{ESC.RESET}]\n"
            f"{ESC.BRIGHT_GREEN}└────${ESC.BRIGHT_YELLOW} "
                           )
        write(ESC.RESET)
        run_command(command)
        
main()

