class Lexer():

    def __init__(self, input_file):
        self.input_file = input_file
        self.keywords = {"bool": "T_BOOLTYPE", "break": "T_BREAK", "continue": "T_CONTINUE", "else": "T_ELSE", "extern":"T_EXTERN", "false":"T_FALSE", "for":"T_FOR", "func":"T_FUNC", "if":"T_IF", "int":"T_INTTYPE", "null":"T_NULL", "package":"T_PACKAGE", "return":"T_RETURN", "string":"T_STRINGTYPE", "true":"T_TRUE", "var":"T_VAR", "void":"T_VOID", "while":"T_WHILE"}
        self.operators = {"{":"T_LCB", "}":"T_RCB", "[":"T_LSB", "]":"T_RSB",",":"T_COMMA",";":"T_SEMICOLON","(":"T_LPAREN",")":"T_RPAREN","=":"T_ASSIGN","-":"T_MINUS","!":"T_NOT","+":"T_PLUS","*":"T_MULT","/":"T_DIV","<":"T_LT",">":"T_GT","%":"T_MOD",".":"T_DOT", "&":"error, and is &&"}
        self.double_operators = {"<<":"T_LEFTSHIFT",">>":"T_RIGHTSHIFT","<=":"T_LEQ",">=":"T_GEQ","==":"T_EQ","!=":"T_NEQ","&&":"T_AND","||":"T_OR"}
        self.tokens = []
        self.lines = []
        self.tokenize()

    def tokenize(self):
        with open(self.input_file,"r") as file:
            # read one line at a time
            for line_num, line in enumerate(file):
                line = line.expandtabs()
                self.lines.append(line)
            # split the line into a list of characters
                char_list = list(line)
                index = 0
                line_length = len(char_list)
                # main loop to iterate over the list of characters in the line
                while index < line_length:
                    lexeme = ""
                    char = char_list[index]
                    match char:
                        # empty string -> skip
                        case " ":
                            index +=1
                            continue
                        # tab character -> skip
                        case "\t":
                            index += 1
                            continue
                        # comment -> skip line
                        case fw_slash if fw_slash== "/" and char_list[index+1] == "/":
                            index +=2
                            break
                        # a letter (uppercase or lowercase) -> identifier or keyword
                        case letter if 65 <= ord(letter) <= 90 or 97 <= ord(letter) <=122 or letter == "_":
                            start_col = index + 1
                            ascii_code = ord(letter)
                            # consume characters until a character different from a letter, number, or underscore is found
                            while (65 <= ascii_code <= 90 or 97 <= ascii_code <=122 or letter == "_" or 48<= ascii_code <=57) and index < line_length:
                                lexeme += letter
                                index +=1
                                if index < line_length:
                                    letter = char_list[index]
                                else:
                                    break
                                ascii_code = ord(letter)
                            # query the token dictionaries to check if it's a valid keyword
                            token_type = self.keywords.get(lexeme)
                            end_col = len(lexeme) - 1 + start_col
                            # if it is a keyword, output the corresponding token type
                            if token_type:
                                self.tokens.append([lexeme, line_num + 1, start_col, end_col, token_type])
                                # print(f"{lexeme}     line {line_num + 1}  Cols  {start_col} - {end_col}  is  {token_type}")
                            # if it is not a keyword, then it's an identifier
                            else:
                                self.tokens.append([lexeme, line_num + 1, start_col, end_col, "T_ID"])
                                #print(f"{lexeme}     line {line_num + 1}  Cols  {start_col} - {end_col}  is  T_IDENTIFIER")

                        # operator
                        case operator if self.operators.get(operator):
                            start_col =  index + 1
                            index+=1
                            look_ahead = char_list[index] if index < line_length else "?" # check next character to see if it's a double operator
                            double_operator = self.double_operators.get(operator + look_ahead)
                            # if it's a double operator, treat it as such
                            if double_operator:
                                index +=1
                                lexeme = operator + look_ahead
                                end_col = len(lexeme) - 1 + start_col
                                self.tokens.append([lexeme, line_num + 1, start_col, end_col, double_operator])
                                # print(f"{lexeme}     line {line_num + 1} Cols {start_col} - {end_col} is {double_operator}")
                            # next character is not part of the operator, treat it as single operator
                            else:
                                lexeme = operator
                                end_col = len(lexeme) - 1 + start_col
                                self.tokens.append([lexeme, line_num + 1, start_col, end_col, self.operators.get(operator)])
                                # print(f"{lexeme}     line {line_num + 1} Cols {start_col} - {end_col} is {operators.get(operator)}")

                        # strings (they start with a quotation mark ("))
                        case letter if letter == "\"":
                            index +=1
                            start_col = index
                            letter = char_list[index]
                            # consume all characters until a closing quotation mark is found
                            while letter != "\"":
                                # handle escaped characters
                                if letter == "\\":
                                    lexeme += letter
                                    index +=1
                                    letter = char_list[index]
                                lexeme += letter
                                index +=1
                                if index < line_length:
                                    letter = char_list[index]
                                else:
                                    break
                            end_col = len(lexeme) + start_col + 1
                            self.tokens.append([lexeme, line_num + 1, start_col, end_col, "T_STRINGCONSTANT"])
                            # print(f"\"{lexeme}\"     line {line_num + 1} Cols  {start_col} - {end_col}  is  T_STRINGCONSTANT (value= \"{lexeme}\")")
                            index +=1
                        # integers
                        case integer if 48<= ord(integer) <=57:
                            start_col = index + 1
                            # consume contiguous characters until a character different from a number is found
                            while 48<= ord(integer) <=57:
                                lexeme += integer
                                index+= 1
                                if index < line_length:
                                    integer = char_list[index]
                                else:
                                    break
                            end_col = len(lexeme) - 1 + start_col
                            self.tokens.append([lexeme, line_num + 1, start_col, end_col, "T_INTCONSTANT"])
                            # print(f"{lexeme}     line {line_num + 1} Cols {start_col} - {end_col}  is  T_IntConstant (value= {lexeme})")
                        # default case
                        case _:
                            break
