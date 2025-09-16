print("Выберите раздел:")
print("1 - Арифметические")
print("2 - Сравнения")
print("3 - Логические")
print("4 - Побитовые")
print("5 - Принадлежность")
print("6 - Тождественность")

try:
    razdel = int(input("Номер: "))
    
    if razdel == 1:
        print("1 +")
        print("2 -")
        print("3 *")
        print("4 /")
        print("5 //")
        print("6 %")
        print("7 **")
        
        z = int(input('Действие: '))
        
        if z == 1:
            a = int(input('Первое: '))
            b = int(input('Второе: '))
            print(a + b)
        elif z == 2:
            a = int(input('Первое: '))
            b = int(input('Второе: '))
            print(a - b)
        elif z == 3:
            a = int(input('Первое: '))
            b = int(input('Второе: '))
            print(a * b)
        elif z == 4:
            a = int(input('Первое: '))
            b = int(input('Второе: '))
            if b == 0:
                print('Делить на 0 нельзя')
            else:
                print(a / b)
        elif z == 5:
            a = int(input('Первое: '))
            b = int(input('Второе: '))
            if b == 0:
                print('Делить на 0 нельзя')
            else:
                print(a // b)
        elif z == 6:
            a = int(input('Первое: '))
            b = int(input('Второе: '))
            if b == 0:
                print('Делить на 0 нельзя')
            else:
                print(a % b)
        elif z == 7:
            a = int(input('Первое: '))
            b = int(input('Второе: '))
            print(a ** b)
    
    elif razdel == 2:
        print("1 ==")
        print("2 !=")
        print("3 >")
        print("4 <")
        print("5 >=")
        print("6 <=")
        
        z = int(input('Действие: '))
        
        a = int(input('Первое: '))
        b = int(input('Второе: '))
        
        if z == 1:
            print(a == b)
        elif z == 2:
            print(a != b)
        elif z == 3:
            print(a > b)
        elif z == 4:
            print(a < b)
        elif z == 5:
            print(a >= b)
        elif z == 6:
            print(a <= b)
    
    elif razdel == 3:
        print("1 and")
        print("2 or")
        print("3 not")
        
        z = int(input('Действие: '))
        
        if z == 3:
            a = input('True/False: ')
            if a == "True":
                a = True
            else:
                a = False
            print(not a)
        else:
            a = input('Первое True/False: ')
            if a == "True":
                a = True
            else:
                a = False
            b = input('Второе True/False: ')
            if b == "True":
                b = True
            else:
                b = False
            if z == 1:
                print(a and b)
            elif z == 2:
                print(a or b)
    
    elif razdel == 4:
        print("1 &")
        print("2 |")
        print("3 ^")
        print("4 ~")
        print("5 <<")
        print("6 >>")
        
        z = int(input('Действие: '))
        
        if z == 4:
            a = int(input('Число: '))
            print(~a)
        else:
            a = int(input('Первое: '))
            b = int(input('Второе: '))
            if z == 1:
                print(a & b)
            elif z == 2:
                print(a | b)
            elif z == 3:
                print(a ^ b)
            elif z == 5:
                print(a << b)
            elif z == 6:
                print(a >> b)
    
    elif razdel == 5:
        print("1 in")
        print("2 not in")
        
        z = int(input('Действие: '))
        
        element = input('Элемент: ')
        sequence = input('Последовательность через пробел: ')
        seq_list = sequence.split()
        
        if z == 1:
            print(element in seq_list)
        elif z == 2:
            print(element not in seq_list)
    
    elif razdel == 6:
        print("1 is")
        print("2 is not")
        
        z = int(input('Действие: '))
        
        a = input('Первое: ')
        b = input('Второе: ')
        try:
            a = int(a)
            b = int(b)
        except:
            pass
        
        if z == 1:
            print(a is b)
        elif z == 2:
            print(a is not b)
    
except ValueError:
    print("Ошибка ввода")