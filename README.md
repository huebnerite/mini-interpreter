# mini-interpreter

This is a interpreter in python that i created to display my ability to use classes and create a mini AST and walk it. (not fully implemented as of yet)

## Examples

```
Input->1 + 1 + 1 + 102
Output-> 105
```

There is errors you can encounter if you enter the input wrong for example
```
Input->1++
Output->Syntax error missing: int
```

## How it works

Tokenizer: Splits the input into two token types :NUMBER, PLUS:
Parser: Loops the tokens checks the order they are in if they are valid they parse if not an error is displayed
ast_build: Turns the individual tokens into equations so NUMBER PLUS NUMBER, will be calculated into 2

note- the AST is not fully completed its not actually being walked its just being looped as i only handle addition not multiplication or division, until that is implemented this is still just a "toy" not a real interpreter or even calculator

## How to run
Edit "Tokenizer("1++")" to any sort of addition.
```
python index.py
```
