"""
阶乘求和: 计算 1! + 2! + 3! + … … + n! 的和
"""

def bootstrap(n):
    result = 0
    j = 1
    while j <= n:
        multi_num = 1
        i = 1
        while i <= j:
            multi_num *= i
            i += 1
        print(f'{multi_num}', sep=',', end='\n')
        result += multi_num
        j += 1
    print(f'result: {result}')
if __name__ == '__main__':
    bootstrap(5)
