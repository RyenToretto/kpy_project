"""
高斯求和: 计算 1 + 2 + 3 + … … + 100 的和
"""

def bootstrap(n):
    result = 0
    for i in range(n+1):
        result += i
    print(f'{result}')
if __name__ == '__main__':
    bootstrap(100)
