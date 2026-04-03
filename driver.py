import argparse
from scanner2 import Lexer
from parser import *
from syntaxError import DecafSyntaxError


def visit(node, tab_num):
    # manage indentation
    for tab in range(tab_num):
        print("    ", end='')
    # print node's name
    print(f"{node.production_name}:")

    tab_num += 1
    # print children
    for child in node.children:
        # omit tokens with no semantic meaning
        if isinstance(child, list) and child[-1] in ["T_LPAREN", "T_RPAREN", "T_LCB", "T_RCB", "T_SEMICOLON", "T_LSB", "T_RSB", "T_COMMA"]:
            pass
        # print terminals
        elif isinstance(child, list):
            for tab in range(tab_num):
                print("    ", end='')

            if child[-1] == "T_ID":
                print("Identifier: ", end='')
            elif child[-1] == "T_INTCONSTANT":
                print("IntConstant: ", end='')
            elif child[-1] in ["T_ASSIGN", "T_DIV", "T_EQ", "T_GEQ", "T_GT", "T_LEFTSHIFT", "T_LEQ", "T_LT", "T_MINUS", "T_MOD", "T_MULT", "T_NEQ", "T_NOT", "T_OR", "T_AND", "T_PLUS", "T_RIGHTSHIFT"]:
                print("Operator: ", end='')
            elif child[-1] == "T_STRINGCONSTANT":
                print(f"StringConstant: \"{child[0]}\"")
                continue

            print(child[0])
        # omit ExprP when it has no children
        elif isinstance(child, ExprP) and len(child.children) == 0:
            pass
        # recursively call visit on the children of a non-terminal
        else:
            visit(child, tab_num)

if __name__ == "__main__":
    # get file from script arguments
    arg_parser = argparse.ArgumentParser()
    arg_parser.add_argument('input_file', help="Path to DECAF20 file")
    args = arg_parser.parse_args()

    # tokenize the input file
    lexer = Lexer(args.input_file)

    # load tokens into parser
    Parser.setTokens(lexer. tokens)
    # load input file into error reporter (for correct error message display)
    Parser.setErrorReport(lexer. lines)

    try:
        # parse tokens by attempting to fulfill the root production rule (Program)
        myProgram = Program()
        # if the root production rule is sucessfully completed, the syntax of the input file is correct
        print("Parsed with no errors!\n")
        # traverse parse tree and print it
        visit(myProgram, 0)

    except DecafSyntaxError as e:
        # syntax error found
        print(str(e))
