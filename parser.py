from errorReport import ErrorReport

class Parser():
    tokens = []
    t_length = 0
    current_token_index = 0

    def __init__(self, production_name):
        self.production_name = production_name
        self.children = []

    @classmethod
    def setTokens(cls, tokens):
        Parser.tokens = tokens
        Parser.t_length = len(tokens)

    @classmethod
    def setErrorReport(cls, lines):

        Parser.tokens.append(["EOF", len(lines)-1, 0, 1, "T_EOF"])
        Parser.error_report = ErrorReport(lines)

    @classmethod
    def reportError(cls, token):
        Parser.error_report.report(token)

    @classmethod
    def isLast(cls):
        if Parser.current_token_index + 1 >= Parser.t_length:
            return True

        return False

    @classmethod
    def peekN(cls, n):
        ahead = []
        for i in range(n):
            future = Parser.current_token_index + i
            ahead.append(Parser.tokens[future])

        return ahead if len(ahead) > 1  else ahead[0]

    @classmethod
    def previous(cls):
        return Parser.tokens[Parser.current_token_index - 1]

    @classmethod
    def consume(cls):
        Parser.current_token_index += 1
        return Parser.previous()

    @classmethod
    def check(cls, t_type):
        if (Parser.peekN(1)[-1] == t_type):
            return True
        else:
            return False

    @classmethod
    def match(cls, *types):
        for t_type in types:
            if Parser.check(t_type):
                return True

        return False


class Program(Parser):
    def __init__(self):
        super().__init__("Program")
        self.findChildren()

    def findChildren(self):
        self.children.append(Externs())


        expected = "T_PACKAGE"
        if Parser.match(expected):
            self.children.append(Parser.consume())
        else:
            problem = Parser.peekN(1)
            Parser.reportError(problem)



        expected = "T_ID"
        if Parser.match(expected):
            self.children.append(Parser.consume())
        else:
            problem = Parser.peekN(1)
            Parser.reportError(problem)



        expected = "T_LCB"
        if Parser.match(expected):
            self.children.append(Parser.consume())
        else:
            problem = Parser.peekN(1)
            Parser.reportError(problem)



        self.children.append(FieldDecls())

        self.children.append(MethodDecls())


        expected = "T_RCB"
        if Parser.match(expected):
            self.children.append(Parser.consume())
        else:
            problem = Parser.peekN(1)
            Parser.reportError(problem)


class Externs(Parser):
    def __init__(self):
        super().__init__("Externs")
        self.findChildren()

    def findChildren(self):
        while Parser.match("T_EXTERN"):
            self.children.append(ExternDefn())

class ExternDefn(Parser):
    def __init__(self):
        super().__init__("ExternDefn")
        self.findChildren()

    def findChildren(self):

        expected = "T_EXTERN"
        if Parser.match(expected):
            self.children.append(Parser.consume())
        else:
            problem = Parser.peekN(1)
            Parser.reportError(problem)


        expected = "T_FUNC"
        if Parser.match(expected):
            self.children.append(Parser.consume())
        else:
            problem = Parser.peekN(1)
            Parser.reportError(problem)



        expected = "T_ID"
        if Parser.match(expected):
            self.children.append(Parser.consume())
        else:
            problem = Parser.peekN(1)
            Parser.reportError(problem)


        expected = "T_LPAREN"
        if Parser.match(expected):
            self.children.append(Parser.consume())
        else:
            problem = Parser.peekN(1)
            Parser.reportError(problem)



        if Parser.match("T_STRINGTYPE", "T_INTTYPE", "T_BOOLTYPE"):
            self.children.append(ExternType())
            while Parser.match("T_COMMA"):
                self.children.append(Parser.consume())
                self.children.append(ExternType())


        expected = "T_RPAREN"
        if Parser.match(expected):
            self.children.append(Parser.consume())
        else:
            problem = Parser.peekN(1)
            Parser.reportError(problem)



        self.children.append(MethodType())

        expected = "T_SEMICOLON"
        if Parser.match(expected):
            self.children.append(Parser.consume())
        else:
            problem = Parser.peekN(1)
            Parser.reportError(problem)




class ExternType(Parser):
    def __init__(self):
        super().__init__("ExternType")
        self.findChildren()

    def findChildren(self):
        if Parser.match("T_STRINGTYPE"):
            self.children.append(Parser.consume())
        else:
            self.children.append(Type())


class Type(Parser):
    def __init__(self):
        super().__init__("Type")
        self.findChildren()

    def findChildren(self):
        if Parser.match("T_INTTYPE", "T_BOOLTYPE"):
            self.children.append(Parser.consume())
        else:
            problem = Parser.peekN(1)
            Parser.reportError(problem)



class MethodType(Parser):
    def __init__(self):
        super().__init__("MethodType")
        self.findChildren()

    def findChildren(self):
        if Parser.match("T_VOID"):
            self.children.append(Parser.consume())
        else:
            self.children.append(Type())


class FieldDecls(Parser):
    def __init__(self):
        super().__init__("FieldDecls")
        self.findChildren()

    def findChildren(self):
        while Parser.match("T_VAR"):
            self.children.append(FieldDecl())


class FieldDecl(Parser):
    def __init__(self):
        super().__init__("FieldDecl")
        self.findChildren()

    def findChildren(self):
        expected = "T_VAR"
        if Parser.match(expected):
            self.children.append(Parser.consume())
        else:
            problem = Parser.peekN(1)
            Parser.reportError(problem)



        expected = "T_ID"
        if Parser.match(expected):
            self.children.append(Parser.consume())
        else:
            problem = Parser.peekN(1)
            Parser.reportError(problem)


        if Parser.match("T_COMMA"):

            while Parser.match("T_COMMA"):
                self.children.append(Parser.consume())
                expected = "T_ID"
                if Parser.match(expected):
                    self.children.append(Parser.consume())
                else:
                    problem = Parser.peekN(1)
                    Parser.reportError(problem)



            if Parser.match("T_INTTYPE","T_BOOLTYPE"):
                self.children.append(Type())

            elif Parser.match("T_LSB"):
                self.children.append(ArrayType())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)


            expected = "T_SEMICOLON"
            if Parser.match(expected):
                self.children.append(Parser.consume())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)


        else:

            if Parser.match("T_INTTYPE","T_BOOLTYPE"):
                self.children.append(Type())

                if Parser.match("T_SEMICOLON"):
                    expected = "T_SEMICOLON"
                    if Parser.match(expected):
                        self.children.append(Parser.consume())
                    else:
                        problem = Parser.peekN(1)
                        Parser.reportError(problem)

                elif Parser.match("T_ASSIGN"):
                    expected = "T_ASSIGN"
                    if Parser.match(expected):
                        self.children.append(Parser.consume())
                    else:
                        problem = Parser.peekN(1)
                        Parser.reportError(problem)

                    self.children.append(Constant())

                    expected = "T_SEMICOLON"
                    if Parser.match(expected):
                        self.children.append(Parser.consume())
                    else:
                        problem = Parser.peekN(1)
                        Parser.reportError(problem)

                else:
                        problem = Parser.peekN(1)
                        Parser.reportError(problem)

            elif Parser.match("T_LSB"):
                self.children.append(ArrayType())

                expected = "T_SEMICOLON"
                if Parser.match(expected):
                    self.children.append(Parser.consume())
                else:
                    problem = Parser.peekN(1)
                    Parser.reportError(problem)

            else:
                    problem = Parser.peekN(1)
                    Parser.reportError(problem)



class ArrayType(Parser):
    def __init__(self):
        super().__init__("ArrayType")
        self.findChildren()

    def findChildren(self):

        expected = "T_LSB"
        if Parser.match(expected):
            self.children.append(Parser.consume())
        else:
            problem = Parser.peekN(1)
            Parser.reportError(problem)



        expected = "T_INTCONSTANT"
        if Parser.match(expected):
            self.children.append(Parser.consume())
        else:
            problem = Parser.peekN(1)
            Parser.reportError(problem)


        expected = "T_RSB"
        if Parser.match(expected):
            self.children.append(Parser.consume())
        else:
            problem = Parser.peekN(1)
            Parser.reportError(problem)



        self.children.append(Type())



class Constant(Parser):
    def __init__(self):
        super().__init__("Constant")
        self.findChildren()

    def findChildren(self):
        if Parser.match("T_INTCONSTANT", "T_CHARCONSTANT"):# right now, the lexer doesn't generate T_CHARCONSTANT, so if required, update the lexer to generate such tokens, until then this second match will never match
            self.children.append(Parser.consume())
        elif Parser.match("T_TRUE", "T_FALSE"):
            self.children.append(BoolConstant())
        else:
            problem = Parser.peekN(1)
            Parser.reportError(problem)



class BoolConstant(Parser):
    def __init__(self):
        super().__init__("BoolConstant")
        self.findChildren()

    def findChildren(self):
        if Parser.match("T_TRUE", "T_FALSE"):
            self.children.append(Parser.consume())
        else:
            problem = Parser.peekN(1)
            Parser.reportError(problem)



class MethodDecls(Parser):
    def __init__(self):
        super().__init__("MethodDecls")
        self.findChildren()

    def findChildren(self):
        while Parser.match("T_FUNC"):
            self.children.append(MethodDecl())


class MethodDecl(Parser):
    def __init__(self):
        super().__init__("MethodDecl")
        self.findChildren()

    def findChildren(self):
        expected = "T_FUNC"
        if Parser.match(expected):
            self.children.append(Parser.consume())
        else:
            problem = Parser.peekN(1)
            Parser.reportError(problem)



        expected = "T_ID"
        if Parser.match(expected):
            self.children.append(Parser.consume())
        else:
            problem = Parser.peekN(1)
            Parser.reportError(problem)



        expected = "T_LPAREN"
        if Parser.match(expected):
            self.children.append(Parser.consume())
        else:
            problem = Parser.peekN(1)
            Parser.reportError(problem)



        if Parser.match("T_ID"):
            expected = "T_ID"
            if Parser.match(expected):
                self.children.append(Parser.consume())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)


            self.children.append(Type())

            while Parser.match("T_COMMA"):
                self.children.append(Parser.consume())
                expected = "T_ID"
                if Parser.match(expected):
                    self.children.append(Parser.consume())
                else:
                    problem = Parser.peekN(1)
                    Parser.reportError(problem)


                self.children.append(Type())


        expected = "T_RPAREN"
        if Parser.match(expected):
            self.children.append(Parser.consume())
        else:
            problem = Parser.peekN(1)
            Parser.reportError(problem)



        self.children.append(MethodType())


        self.children.append(Block())



class Block(Parser):
    def __init__(self):
        super().__init__("Block")
        self.findChildren()

    def findChildren(self):

        expected = "T_LCB"
        if Parser.match(expected):
            self.children.append(Parser.consume())
        else:
            problem = Parser.peekN(1)
            Parser.reportError(problem)



        self.children.append(VarDecls())


        self.children.append(Statements())


        expected = "T_RCB"
        if Parser.match(expected):
            self.children.append(Parser.consume())
        else:
            problem = Parser.peekN(1)
            Parser.reportError(problem)



class VarDecls(Parser):
    def __init__(self):
        super().__init__("VarDecls")
        self.findChildren()

    def findChildren(self):
        while Parser.match("T_VAR"):
            self.children.append(VarDecl())


class VarDecl(Parser):
    def __init__(self):
        super().__init__("VarDecl")
        self.findChildren()

    def findChildren(self):
        expected = "T_VAR"
        if Parser.match(expected):
            self.children.append(Parser.consume())
        else:
            problem = Parser.peekN(1)
            Parser.reportError(problem)



        expected = "T_ID"
        if Parser.match(expected):
            self.children.append(Parser.consume())
        else:
            problem = Parser.peekN(1)
            Parser.reportError(problem)


        while Parser.match("T_COMMA"):
                self.children.append(Parser.consume())
                expected = "T_ID"
                if Parser.match(expected):
                    self.children.append(Parser.consume())
                else:
                    problem = Parser.peekN(1)
                    Parser.reportError(problem)



        self.children.append(Type())


        expected = "T_SEMICOLON"
        if Parser.match(expected):
            self.children.append(Parser.consume())
        else:
            problem = Parser.peekN(1)
            Parser.reportError(problem)




class Statements(Parser):
    def __init__(self):
        super().__init__("Statements")
        self.findChildren()

    def findChildren(self):
        while Parser.match("T_LCB", "T_ID", "T_IF", "T_WHILE", "T_FOR", "T_RETURN", "T_BREAK", "T_CONTINUE"):
            self.children.append(Statement())


class Statement(Parser):
    def __init__(self):
        super().__init__("Statement")
        self.findChildren()

    def findChildren(self):
        if Parser.match("T_LCB"):
            self.children.append(Block())

        elif Parser.match("T_ID") and Parser.peekN(2)[-1][-1] == "T_LPAREN":
            self.children.append(MethodCall())

            expected = "T_SEMICOLON"
            if Parser.match(expected):
                self.children.append(Parser.consume())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)


        elif Parser.match("T_ID"):
            self.children.append(Assign())

            expected = "T_SEMICOLON"
            if Parser.match(expected):
                self.children.append(Parser.consume())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)


        elif Parser.match("T_IF"):

            expected = "T_IF"
            if Parser.match(expected):
                self.children.append(Parser.consume())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)



            expected = "T_LPAREN"
            if Parser.match(expected):
                self.children.append(Parser.consume())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)



            self.children.append(Expr())


            expected = "T_RPAREN"
            if Parser.match(expected):
                self.children.append(Parser.consume())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)



            self.children.append(Block())


            if Parser.match("T_ELSE"):
                expected = "T_ELSE"
                if Parser.match(expected):
                    self.children.append(Parser.consume())
                else:
                    problem = Parser.peekN(1)
                    Parser.reportError(problem)



                self.children.append(Block())



        elif Parser.match("T_WHILE"):

            expected = "T_WHILE"
            if Parser.match(expected):
                self.children.append(Parser.consume())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)


            expected = "T_LPAREN"
            if Parser.match(expected):
                self.children.append(Parser.consume())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)



            self.children.append(Expr())


            expected = "T_RPAREN"
            if Parser.match(expected):
                self.children.append(Parser.consume())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)



            self.children.append(Block())


        elif Parser.match("T_FOR"):

            expected = "T_FOR"
            if Parser.match(expected):
                self.children.append(Parser.consume())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)



            expected = "T_LPAREN"
            if Parser.match(expected):
                self.children.append(Parser.consume())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)



            self.children.append(Assign())
            while Parser.match("T_COMMA"):
                self.children.append(Parser.consume())
                self.children.append(Assign())


            expected = "T_SEMICOLON"
            if Parser.match(expected):
                self.children.append(Parser.consume())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)



            self.children.append(Expr())


            expected = "T_SEMICOLON"
            if Parser.match(expected):
                self.children.append(Parser.consume())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)



            self.children.append(Assign())
            while Parser.match("T_COMMA"):
                self.children.append(Parser.consume())
                self.children.append(Assign())


            expected = "T_RPAREN"
            if Parser.match(expected):
                self.children.append(Parser.consume())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)



            self.children.append(Block())



        elif Parser.match("T_RETURN"):

            expected = "T_RETURN"
            if Parser.match(expected):
                self.children.append(Parser.consume())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)



            if Parser.match("T_LPAREN"):

                expected = "T_LPAREN"
                if Parser.match(expected):
                    self.children.append(Parser.consume())
                else:
                    problem = Parser.peekN(1)
                    Parser.reportError(problem)



                if Parser.match("T_ID", "T_INTCONSTANT", "T_CHARCONSTANT", "T_TRUE", "T_FALSE", "T_NOT", "T_MINUS", "T_LPAREN"):
                    self.children.append(Expr())


                expected = "T_RPAREN"
                if Parser.match(expected):
                    self.children.append(Parser.consume())
                else:
                    problem = Parser.peekN(1)
                    Parser.reportError(problem)



            expected = "T_SEMICOLON"
            if Parser.match(expected):
                self.children.append(Parser.consume())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)




        elif Parser.match("T_BREAK"):

            expected = "T_BREAK"
            if Parser.match(expected):
                self.children.append(Parser.consume())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)



            expected = "T_SEMICOLON"
            if Parser.match(expected):
                self.children.append(Parser.consume())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)




        elif Parser.match("T_CONTINUE"):

            expected = "T_CONTINUE"
            if Parser.match(expected):
                self.children.append(Parser.consume())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)



            expected = "T_SEMICOLON"
            if Parser.match(expected):
                self.children.append(Parser.consume())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)


class Assign(Parser):
    def __init__(self):
        super().__init__("Assign")
        self.findChildren()

    def findChildren(self):

        self.children.append(Lvalue())


        expected = "T_ASSIGN"
        if Parser.match(expected):
            self.children.append(Parser.consume())
        else:
            problem = Parser.peekN(1)
            Parser.reportError(problem)



        self.children.append(Expr())

class Lvalue(Parser):
    def __init__(self):
        super().__init__("Lvalue")
        self.findChildren()

    def findChildren(self):

        expected = "T_ID"
        if Parser.match(expected):
            self.children.append(Parser.consume())
        else:
            problem = Parser.peekN(1)
            Parser.reportError(problem)



        if Parser.match("T_LSB"):

            expected = "T_LSB"
            if Parser.match(expected):
                self.children.append(Parser.consume())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)



            self.children.append(Expr())


            expected = "T_RSB"
            if Parser.match(expected):
                self.children.append(Parser.consume())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)



class Expr(Parser):
    def __init__(self):
        super().__init__("Expr")
        self.findChildren()

    def findChildren(self):

        if Parser.match("T_INTCONSTANT", "T_CHARCONSTANT", "T_TRUE", "T_FALSE"):
            self.children.append(Constant())
            self.children.append(ExprP())

        elif Parser.match("T_NOT", "T_MINUS"):
            self.children.append(UnaryOperator())
            self.children.append(Expr())
            self.children.append(ExprP())

        elif Parser.match("T_LPAREN"):

            expected = "T_LPAREN"
            if Parser.match(expected):
                self.children.append(Parser.consume())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)



            self.children.append(Expr())


            expected = "T_RPAREN"
            if Parser.match(expected):
                self.children.append(Parser.consume())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)


            self.children.append(ExprP())


        elif Parser.match("T_ID") and Parser.peekN(2)[-1][-1] == "T_LSB":

            expected = "T_ID"
            if Parser.match(expected):
                self.children.append(Parser.consume())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)



            expected = "T_LSB"
            if Parser.match(expected):
                self.children.append(Parser.consume())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)



            self.children.append(Expr())


            expected = "T_RSB"
            if Parser.match(expected):
                self.children.append(Parser.consume())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)


            self.children.append(ExprP())

        elif Parser.match("T_ID") and Parser.peekN(2)[-1][-1] == "T_LPAREN":
            self.children.append(MethodCall())
            self.children.append(ExprP())


        elif Parser.match("T_ID"):
            expected = "T_ID"
            if Parser.match(expected):
                self.children.append(Parser.consume())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)


            self.children.append(ExprP())


        else:
            problem = Parser.peekN(1)
            Parser.reportError(problem)




class MethodCall(Parser):
    def __init__(self):
        super().__init__("MethodCall")
        self.findChildren()

    def findChildren(self):

        expected = "T_ID"
        if Parser.match(expected):
            self.children.append(Parser.consume())
        else:
            problem = Parser.peekN(1)
            Parser.reportError(problem)



        expected = "T_LPAREN"
        if Parser.match(expected):
            self.children.append(Parser.consume())
        else:
            problem = Parser.peekN(1)
            Parser.reportError(problem)



        if Parser.match("T_ID", "T_INTCONSTANT", "T_CHARCONSTANT", "T_TRUE", "T_FALSE", "T_STRINGCONSTANT"):
            self.children.append(MethodArg())
            while Parser.match("T_COMMA"):
                self.children.append(Parser.consume())
                self.children.append(MethodArg())


        expected = "T_RPAREN"
        if Parser.match(expected):
            self.children.append(Parser.consume())
        else:
            problem = Parser.peekN(1)
            Parser.reportError(problem)





class MethodArg(Parser):
    def __init__(self):
        super().__init__("MethodArg")
        self.findChildren()

    def findChildren(self):
        if Parser.match("T_ID", "T_INTCONSTANT", "T_CHARCONSTANT", "T_TRUE", "T_FALSE", "T_NOT", "T_MINUS", "T_LPAREN"):
            self.children.append(Expr())

        elif Parser.match("T_STRINGCONSTANT"):

            expected = "T_STRINGCONSTANT"
            if Parser.match(expected):
                self.children.append(Parser.consume())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)


        else:
            problem = Parser.peekN(1)
            Parser.reportError(problem)





class UnaryOperator(Parser):
    def __init__(self):
        super().__init__("UnaryOperator")
        self.findChildren()

    def findChildren(self):
        if Parser.match("T_NOT"):
            self.children.append(UnaryNot())

        elif Parser.match("T_MINUS"):
            self.children.append(UnaryMinus())

        else:
            problem = Parser.peekN(1)
            Parser.reportError(problem)





class UnaryNot(Parser):
    def __init__(self):
        super().__init__("UnaryNot")
        self.findChildren()

    def findChildren(self):

        expected = "T_NOT"
        if Parser.match(expected):
            self.children.append(Parser.consume())
        else:
            problem = Parser.peekN(1)
            Parser.reportError(problem)




class UnaryMinus(Parser):
    def __init__(self):
        super().__init__("UnaryMinus")
        self.findChildren()

    def findChildren(self):

        expected = "T_MINUS"
        if Parser.match(expected):
            self.children.append(Parser.consume())
        else:
            problem = Parser.peekN(1)
            Parser.reportError(problem)




class BinaryOperator(Parser):
    def __init__(self):
        super().__init__("BinaryOperator")
        self.findChildren()

    def findChildren(self):

        if Parser.match("T_PLUS", "T_MINUS", "T_MULT", "T_DIV", "T_LEFTSHIFT", "T_RIGHTSHIFT", "T_MOD"):
            self.children.append(ArithmeticOperator())

        elif Parser.match("T_EQ", "T_NEQ", "T_LT", "T_LEQ", "T_GT", "T_GEQ", "T_AND", "T_OR"):
            self.children.append(BooleanOperator())

        else:
            problem = Parser.peekN(1)
            Parser.reportError(problem)





class ArithmeticOperator(Parser):
    def __init__(self):
        super().__init__("ArithmeticOperator")
        self.findChildren()

    def findChildren(self):

        if Parser.match("T_PLUS"):
            expected = "T_PLUS"
            if Parser.match(expected):
                self.children.append(Parser.consume())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)



        elif Parser.match("T_MINUS"):
            expected = "T_MINUS"
            if Parser.match(expected):
                self.children.append(Parser.consume())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)



        elif Parser.match("T_MULT"):
            expected = "T_MULT"
            if Parser.match(expected):
                self.children.append(Parser.consume())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)



        elif Parser.match("T_DIV"):
            expected = "T_DIV"
            if Parser.match(expected):
                self.children.append(Parser.consume())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)



        elif Parser.match("T_LEFTSHIFT"):
            expected = "T_LEFTSHIFT"
            if Parser.match(expected):
                self.children.append(Parser.consume())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)



        elif Parser.match("T_RIGHTSHIFT"):
            expected = "T_RIGHTSHIFT"
            if Parser.match(expected):
                self.children.append(Parser.consume())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)



        elif Parser.match("T_MOD"):
            expected = "T_MOD"
            if Parser.match(expected):
                self.children.append(Parser.consume())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)



        else:
            problem = Parser.peekN(1)
            Parser.reportError(problem)




class BooleanOperator(Parser):
    def __init__(self):
        super().__init__("BooleanOperator")
        self.findChildren()

    def findChildren(self):
        if Parser.match("T_EQ"):
            expected = "T_EQ"
            if Parser.match(expected):
                self.children.append(Parser.consume())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)



        elif Parser.match("T_NEQ"):
            expected = "T_NEQ"
            if Parser.match(expected):
                self.children.append(Parser.consume())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)



        elif Parser.match("T_LT"):
            expected = "T_LT"
            if Parser.match(expected):
                self.children.append(Parser.consume())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)



        elif Parser.match("T_LEQ"):
            expected = "T_LEQ"
            if Parser.match(expected):
                self.children.append(Parser.consume())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)



        elif Parser.match("T_GT"):
            expected = "T_GT"
            if Parser.match(expected):
                self.children.append(Parser.consume())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)



        elif Parser.match("T_GEQ"):
            expected = "T_GEQ"
            if Parser.match(expected):
                self.children.append(Parser.consume())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)



        elif Parser.match("T_AND"):
            expected = "T_AND"
            if Parser.match(expected):
                self.children.append(Parser.consume())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)



        elif Parser.match("T_OR"):
            expected = "T_OR"
            if Parser.match(expected):
                self.children.append(Parser.consume())
            else:
                problem = Parser.peekN(1)
                Parser.reportError(problem)



        else:
            problem = Parser.peekN(1)
            Parser.reportError(problem)




class ExprP(Parser):
    def __init__(self):
        super().__init__("ExprP")
        self.findChildren()

    def findChildren(self):

        if Parser.match("T_PLUS", "T_MINUS", "T_MULT", "T_DIV", "T_LEFTSHIFT", "T_RIGHTSHIFT", "T_MOD", "T_EQ", "T_NEQ", "T_LT", "T_LEQ", "T_GT", "T_GEQ", "T_AND", "T_OR"):
            self.children.append(BinaryOperator())

            self.children.append(Expr())

            self.children.append(ExprP())
