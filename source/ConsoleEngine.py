import sys, subprocess, os, time, platform

class ESC:
    # Screen
    DELLINE = "\033[2K"
    CLEAR = "\033[2J\033[H"

    # Colors
    BLACK = "\033[30m"
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    MAGENTA = "\033[35m"
    CYAN = "\033[36m"
    WHITE = "\033[37m"

    # Bright colors
    BRIGHT_BLACK = "\033[90m"
    BRIGHT_RED = "\033[91m"
    BRIGHT_GREEN = "\033[92m"
    BRIGHT_YELLOW = "\033[93m"
    BRIGHT_BLUE = "\033[94m"
    BRIGHT_MAGENTA = "\033[95m"
    BRIGHT_CYAN = "\033[96m"
    BRIGHT_WHITE = "\033[97m"

    # Styles
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    UNDERLINE = "\033[4m"
    BLINK = "\033[5m"
    REVERSE = "\033[7m"

    # Cursor
    CURSOR_HOME = "\033[H"
    CURSOR_HIDE = "\033[?25l"
    CURSOR_SHOW = "\033[?25h"

    # Terminal
    TITLE = "\033]0;{0}\007"
    SAVE_SCREEN = "\033[?47h"
    RESTORE_SCREEN = "\033[?47l"

def write(*args, sep = " ",end = "",file = sys.stdout, flush = True) -> None:
    file.write(sep.join(map(str, args)) + end)

    if flush:
        file.flush()

def writeln(*args, sep = "",end = "\n",file = sys.stdout, flush = True) -> None:
    write(*args, sep = sep, end = end, file = file, flush = flush)

def CLEAR():
    os.system('cls' if os.name == 'nt' else 'clear')

def readline(prompt: object = "") -> str:
    write(prompt)
    try:
        return sys.stdin.readline().rstrip("\n")
    except KeyboardInterrupt:
        writeln("KeyboardInterrupt")
        return ""

class shell:
    @staticmethod
    def cmd(command, shell=True) -> None:
        subprocess.run(command, shell=shell)

    @staticmethod
    def getcd() -> str:
        return os.getcwd()

    @staticmethod
    def delfile(file) -> None:
        os.remove(file)

    @staticmethod
    def chdr(path) -> None:
        os.chdir(path)

    @staticmethod
    def rmdir(path) -> None:
        os.rmdir(path)

    @staticmethod
    def mkdir(path) -> None:
        os.mkdir(path)

    @staticmethod
    def exists(path) -> bool:
        return os.path.exists(path)

    @staticmethod
    def isfile(path) -> bool:
        return os.path.isfile(path)

    @staticmethod
    def isdir(path) -> bool:
        return os.path.isdir(path)

def pause(prompt: object = "Press Enter To Continue...") -> None:
    readline(prompt=prompt)

class bannerconsole:
    def __init__(
            self, 
            nameapp = "App Name",
            version = "1.0", author = "xxx", 
            copyrightapp = "copyright (c) year Author" ) -> None:
        
        self.nameapp = nameapp
        self.version = version
        self.author = author
        self.copyright = copyrightapp

    def __call__(self, model = 1) -> None:
        if model in [1, 2, 3 ]:
            if model == 1:
                writeln(f"{self.author} {self.nameapp} Version[{self.version}]")
                writeln(f"{self.copyright}")

            elif model == 2:
                writeln(f"{self.nameapp} from {self.author} Version[{self.version}]")
                writeln(f"{self.copyright}")

            elif model == 3:
                writeln(f"{self.author} {self.nameapp} Version {self.version}")
                writeln(f"{self.copyright}")

        else:
            writeln(ESC.RED + "You can only select models from 1 to 3." + ESC.RESET)

def typewrite(value, sep=" ", end="", file = sys.stdout, flush = True) -> None:
    for i in value:
        write(i, sep = sep, end="", file = file, flush = flush)

    write(end, file = file, flush = flush)

def typewriteln(value, sep=" ", end="\n", file = sys.stdout, flush = True) -> None:
    typewrite(value, sep=sep, end=end, file = file, flush = flush)

def overwrite(value, sep=" ", end="", file=sys.stdout, flush=True) -> None:
    write("\r"+ESC.DELLINE, file=file, flush=flush)
    write(value, sep=sep, end=end, file=file, flush=flush)

def title(title):
    write(ESC.TITLE.format(title))

def writeColor(value, sep=" ", end="", file=sys.stdout, color=ESC.RED, flush=True, reset=True) -> None:
    if reset:
        write(f"{color}{value}{ESC.RESET}",sep=sep, end=end, file=file, flush=flush)

    else:
        write(f"{color}{value}",sep=sep, end=end, file=file, flush=flush)

def writeColorln(value, sep=" ", end="\n", file=sys.stdout, color=ESC.RED, flush=True, reset=True) -> None:
    writeColor(value, sep=sep, end=end, file=file, color=color, flush=flush, reset=reset)

def overwriteln(value, sep=" ", end="\n", file=sys.stdout, flush=True) -> None:
    write("\r"+ESC.DELLINE, file=file, flush=flush)
    write(value, sep=sep, end=end, file=file, flush=flush)

def wait(timer, file=time) ->None:
    file.sleep(timer)