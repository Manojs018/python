class InvalidFormulaException(Exception):
    pass

def evaluate(formula):
    f = formula.split()

    if f[1] == '+' or f[1] == '-' or f[1] == '*' or f[1] == '/':
        op1 = int(f[0])
        op2 = int(f[2])

        if f[1] == '+':
            res = op1 + op2
        elif f[1] == '-':
            res = op1 - op2
        elif f[1] == '*':
            res == op1 * op2
        else:
            res = op1 / op2

        return res

    else:
        raise InvalidFormulaException("the formula should be in the form of Ex:10 + 15")

formula = (input("Enter a formula")) 
  
try:
   
    print(evaluate(formula))

except InvalidFormulaException as e:
    print(e)