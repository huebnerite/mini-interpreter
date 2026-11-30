from dataclasses import dataclass

@dataclass
class Value:
    Val: int

@dataclass
class Plus:
    left: object
    right: object

class Tokenizer:
    PLUS    = "PLUS"
    NUMBER  = "NUMBER"

    def __init__(self, text):
        self.text = text
        self.pos = 0

    def tokenize(self):
        tokens = []
        for s, i in enumerate(self.text):
            if i.isspace():
                continue
            if i == "+":
                tokens.append((self.PLUS, "+"))
            elif s > 0 and self.text[s-1].isdigit():
                continue
            elif i.isdigit():
                num = i
                for y in range(s+1, len(self.text)):
                    if self.text[y].isdigit():
                        num = int(str(num) + str(self.text[y]))
                    else:
                        break
                tokens.append((self.NUMBER, num))

        return tokens
    

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.ast = {}

    def parse(self):
        if self.tokens[0][0] == "PLUS":
            print("Syntax Error starting: +")
            return
        for index, token in enumerate(self.tokens):
            token_type = token[0]
            value = token[1]
            before = self.tokens[index-1]
            # print(index, token)
            if token_type == "PLUS":
                if before[0] != "NUMBER":
                    print("Syntax Error: ++")
                    return
                elif index >= len(self.tokens)-1:
                    print("Syntax error ending: +")
                    return
                elif self.tokens[index+1][0] != "NUMBER":
                    print("Syntax error missing: int")
                    return

        self.ast_build()

        

    def ast_build(self):
        firstval = self.tokens[0][1]
        AST = Value(firstval)
        total = 0

        for i in self.tokens[1:]:
            if i[0] != "NUMBER":
                continue
            AST = Plus(left=AST, right=Value(i[1]))

        
        while isinstance(AST, Plus):
            total += int(AST.right.Val)
            AST = AST.left
        total += int(AST.Val)

        print(total)


T = Tokenizer("1++")
result = T.tokenize()
P = Parser(result)
P.parse()