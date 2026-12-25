class Parser:
    def __init__(self, inpath: str) -> None:
        if not inpath.endswith(".asm"):
            raise ValueError(f"{inpath}: invalid file, should end with .asm")
        self.__infile = open(inpath, "r")  # noqa: SIM115
        self.__line_number = 0
        self.__eof = False

    def end_of_file(self) -> bool:
        return self.__line == ""

    def advance(self) -> None:
        self.__line = ""
        while self.__line == "" and not self.__eof:
            self.__line = self.__infile.readline()
            self.__line_number += 1
            if self.__line == "":
                self.__eof = True
            self.__line = self.__line.split("//")[0].strip()
        
    def instruction_type(self) -> str:
        if self.__line[0] == '(':
            if self.__line[1] not in ":$._" and not self.__line[1].isalpha():
                raise ValueError(f"Line {self.__line_number}: expected ':', '$', '.', '_', or a letter")
            return "L"
        elif self.__line[0] == '@':
            if self.__line[1].isnumeric():
                if not self.__line[1:].isnumeric():
                    raise ValueError(f"Line {self.__line_number}: expected end of input")
            elif self.__line[1] not in ":$._" and not self.__line[1].isalpha():
                raise ValueError(f"Line {self.__line_number}: expected a digit, ':', '$', '.', '_', or a letter")
            return "A"
        else:
            return "C"
        
    def symbol(self) -> str:
        if self.__line[0] == "(":
            return self.__line[1:-1]
        else:
            return self.__line[1:]
    
    def dest(self) -> str:
        if '=' in self.__line:
            return self.__line.split('=')[0]
        else:
            return ''

    def comp(self) -> str:
        return self.__line.split('=')[-1].split(';')[0]

    def jump(self) -> str:
        if ';' in self.__line:
            return self.__line.split(';')[-1]
        else:
            return ''

    def close(self) -> None:
        self.__infile.close()

        


