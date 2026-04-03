# custom error class to indicate a syntax error in the input file
class DecafSyntaxError (Exception):
    def __init__(self, message):
        super().__init__(message)
