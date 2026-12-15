"""
高斯求和: 计算 1 + 2 + 3 + … … + 100 的和
"""

def bootstrap():
    for i in range(100, 1000):
        num = str(i)
        bai = int(num[0])
        shi = int(num[1])
        ge = int(num[2])
        if (ge**3 + shi**3 + bai**3) == i:
            print(f'{bai**3} + {shi**3} + {ge**3} = {i}')
if __name__ == '__main__':
    bootstrap()
