from syntaxError import DecafSyntaxError

# class in charge of handling the error display
class ErrorReport:
    def __init__(self, lines):
        # load original input file
        self.lines = lines

    def report(self, token):
        # get the line wehre the problematic token is
        problem_line = self.lines[token[1] - 1]

        # highlight where in the line the error is present
        indicator = ""
        for col in range(token[3]):
            if col < token[2]-1:
                indicator += " "
            else:
                indicator += "^"

        # if the problematic token is an EOF token, then it probably is a closing "}" error
        if token[-1] == "T_EOF":
            # throw/raise error with appropriate information
            raise DecafSyntaxError(f"\n*** Error line {token[1]}\n{problem_line}{indicator}\nMissing closing culry brace?\n*** syntax error\n")

        # throw/raise error with appropriate information
        raise DecafSyntaxError(f"\n*** Error line {token[1]}\n{problem_line}{indicator}\n*** syntax error\n")
