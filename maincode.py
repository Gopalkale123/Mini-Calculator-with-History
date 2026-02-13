History_file= "History.txt"

def show_history():
    file=open(History_file, "r")
    lines=file.readlines()
    if len(lines)==0:
        print("No History found!")

    else:
        for line in reversed(lines):
            print(line.strip())

    file.close()


def clear_History():
    file=open(History_file, 'w')
    file.closed()
    print('History Cleared. ')

def save_to_History(equation, result):
    file=open(History_file, "a")
    file.write(equation + "=" + str(result) + "\n")
    file.close()

def calculate(user_input):
    parts=user_input.split()
    if len(parts) !=3:
        print('invalid input. Use format: number operator number (eg.8 + 8)')
        return
    
    num1=float(parts[0])
    op=parts[1]
    num2=float(parts[2])

    if op=="+":
        result=num1 + num2

    elif op=="-":
        result=num1-num2

    elif op=="*":
        result=num1*num2

    elif op=='/':
        if num2==0:
            print('cannot divide by zero')
            return
        result=num1/num2

    else:
        print("Invalid Operator. Use only +,-,*,/")
        return
    
    if int(result)==result:
        result=int(result)
    print("result:" , result)
    save_to_History(user_input, result)

def main():
    print('---simple Calculator (type history, clear or exit)')

    while True:
        user_input=input("Enter calculation(+ - * /) or command (history, clear, exist): ").strip()

        if user_input=='exist':
            print('Goodbye')
            break
        elif user_input=='history':
            show_history()

        elif user_input=="clear":
            clear_History()

        else:
            calculate(user_input)

main()


print("thank you")