"""
99乘法表
"""

def bootstrap(x):
    for j in range(x):
        line = j + 1
        for i in range(line):
            col = i + 1
            print(f'{col}*{line}={col * line}', sep='', end='\t')
        print('', sep='', end='\n')
if __name__ == '__main__':
    bootstrap(9)
