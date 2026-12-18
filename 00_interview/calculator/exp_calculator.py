def run_calculator():
    while True:
        try:
            operation = input('\n请输入一个四则运算的式子：')
            if '+' in operation:
                o_list = operation.split('+')
                o1 = int(o_list[0])
                o2 = int(o_list[1])
                print(o1 + o2)
            elif '-' in operation:
                o_list = operation.split('-')
                o1 = int(o_list[0])
                o2 = int(o_list[1])
                print(o1 - o2)
            elif '*' in operation:
                o_list = operation.split('*')
                o1 = int(o_list[0])
                o2 = int(o_list[1])
                print(o1 * o2)
            elif '/' in operation:
                o_list = operation.split('/')
                o1 = int(o_list[0])
                o2 = int(o_list[1])
                print(o1 / o2)
            elif 'C' in operation:
                break
            else:
                print('请输入正确格式的四则运算~')
        except ZeroDivisionError as err:
            print('除数不能为0')
        except Exception as err:
            print(err)
def bootstrap():
    run_calculator()
if __name__ == '__main__':
    bootstrap()
