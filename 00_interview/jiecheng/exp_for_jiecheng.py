"""
阶乘求和: 计算 1! + 2! + 3! + … … + n! 的和
"""

def bootstrap(n):
    result = 0
    for j in range(n):
        multi_num = 1
        for i in range(j + 1):
            multi_num *= i + 1
        print(f'{multi_num}', sep=',', end='\n')
        result += multi_num
    print(f'result: {result}')
if __name__ == '__main__':
    bootstrap(5)
