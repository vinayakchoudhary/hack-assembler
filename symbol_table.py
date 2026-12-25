class SymbolTable:
    def __init__(self) -> None:
        self.__table = {"R0":0, "R1":1, "R2":2, "R3":3, "R4":4, "R5":5, "R6":6, "R7":7, "R8":8, "R9":9, "R10":10, "R11":11, "R12":12, "R13":13, "R14":14, "R15":15, "SCREEN":16384, "KBD":24576, "SP":0, "LCL":1, "ARG":2, "THIS":3, "THAT":4}
        self.__next_address = 16

    def __str__(self) -> str:
        return str(self.__table)
    
    def add_entry(self, symbol: str, address: int) -> None:
        self.__table[symbol] = address

    def add_variable(self, symbol: str) -> None:
        self.__table[symbol] = self.__next_address
        self.__next_address += 1
    
    def contains(self, symbol: str) -> bool:
        return symbol in self.__table

    def get_address(self, symbol: str) -> int:
        return self.__table[symbol]
