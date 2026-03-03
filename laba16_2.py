import sys
class Calculator:
    def __init__(self):
        self.history = [0.0] #изначально равно 0
        self.redo_stack=[] #Стек для отмененных действий

    def get_curr_val(self):
        #текущее значение - это последний элемнт в истории
        return self.history[-1]

    def execute_command(self,command_str):
        tokens = command_str.split()
        if not tokens:
            return
        cmd = tokens[0].lower()

        if cmd in ('+','-','*','/'):
            try:
                num = float(tokens[1])
                current = self.get_curr_val()
                if cmd == '+': new_val = current + num
                elif cmd == '-': new_val = current - num
                elif cmd == '*': new_val = current * num
                elif cmd == '/':
                    if num == 0:
                        print('ошибка деления на 0')
                        return
                    new_val = current / num
                self.history.append(new_val)
                self.redo_stack.clear()
            except (IndexError, ValueError):
                print('Ошибка, ввведите число полсе оператора')
        elif cmd == 'undo':
            #
            if len(self.history)>1:
                last_val = self.history.pop()
                self.redo_stack.append(last_val)
        elif cmd == 'redo':
            if self.redo_stack:
                restored_val = self.redo_stack.pop()
                self.history.append(restored_val)
        elif cmd == 'stop':
            sys.exit()


calc = Calculator()
print(calc.get_curr_val())
# Запускаем бесконечный цикл
while True:
    cmd = input("> ")
    calc.execute_command(cmd)
    print(calc.get_curr_val())