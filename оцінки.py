a =int(input("введить оцінку: "))

if  90 <= a <=100:
     print(f"{a} A(5)-відмінно")
elif 82 <= a <=89:
     print(f"{a} B(4+)-Дуже Добре")
elif 74 <= a <=81:
     print(f"{a} C(4)-Добре")
elif 64 <= a <=73:
     print(f"{a} D(3+)-Задовільно")
elif 60 <= a <=63:
     print(f"{a} E(3)-Задовільно")
elif 35 <= a <= 59:
     print(f"{a} FX(2)-Не задовільно")
elif 1  <= a <= 34:
    print(f"{a} F(1)-Не задовільно")
else:
    print("не коректні данні")