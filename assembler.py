from sys import argv

import codegen
from parser import Parser
from symbol_table import SymbolTable


def assemble(inpath: str, outpath: str) -> None:
    symbol_table = assemble_first_pass(inpath)
    assemble_second_pass(inpath, outpath, symbol_table)
    
    
def assemble_first_pass(inpath: str) -> SymbolTable:
    parser = Parser(inpath)
    parser.advance()
    symbol_table = SymbolTable()
    line_number = 0
    while not parser.end_of_file():
        if parser.instruction_type() == "L":
            symbol_table.add_entry(parser.symbol(), line_number)
        else:
            line_number += 1
        parser.advance()
    parser.close()
    return symbol_table
    

def assemble_second_pass(inpath: str, outpath: str, symbol_table: SymbolTable) -> None:
    first_line = True
    with open(outpath, "w") as outfile:
        parser = Parser(inpath)
        parser.advance()
        while not parser.end_of_file():
            if parser.instruction_type() != "L":
                if not first_line:
                    outfile.write("\n")
                else:
                    first_line = False
                    
            if parser.instruction_type() == "A":
                if parser.symbol().isnumeric():
                    outfile.write(f"0{int(parser.symbol()):015b}")
                else:
                    if not symbol_table.contains(parser.symbol()):
                        symbol_table.add_variable(parser.symbol())
                    outfile.write(f"0{symbol_table.get_address(parser.symbol()):015b}")

            elif parser.instruction_type() == "C":
                outfile.write(f"111{codegen.comp(parser.comp())}{codegen.dest(parser.dest())}{codegen.jump(parser.jump())}")

            parser.advance()
    parser.close()


if __name__ == "__main__":
    inpath = argv[1]
    outpath = argv[2] if len(argv) == 3 else inpath[:-4] + ".hack"
    assemble(inpath, outpath)


