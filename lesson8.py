import calc

while  True:

        a = int(input("a:"))
        b = int(input("b:"))
        c = input("Виберіть дію(+,-,*,/,^,%,√,//,!)")
        if c=='+':
          print(f"{a}+{b}={calc.plus(a, b)}")
        elif c=="-":
          print(f"{a}-{b}={calc.min(a, b)}")
        elif c=='*':
           print(f"{a}*{b}={calc.mul(a, b)}")
        elif c=='/':
          print(f"{a}/{b}={calc.add(a, b)}")
        elif c == '^':
          print(f"{a}^{b}={calc.romb(a, b)}")
        elif c == '%':
            print(f"{a}%{b}={calc.bom(a, b)}")
        elif c == '√':
            print(f"{a}√{b}={calc.mult(a, b)}")
        elif c == '//':
            print(f"{a}//{b}={calc.goog(a, b)}")
        elif c == '!':
            print(f"!{a}={calc.factorial(a)}")
        else:
             print("Input error")
        if input("Continue (Y/N)? ").lower() == 'n':
            break



