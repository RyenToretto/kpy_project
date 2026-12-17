"""
输入年月日“2026-12-16”, 输出这一天是这一年的第多少天
"""

def is_leap_year(year: int) -> bool:
    if year <= 1582:
        raise ValueError("年份必须大于1582")

    # 核心逻辑：(是4的倍数 且 不是100的倍数) 或 (是400的倍数)
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

def bootstrap(date):
    print(f'\n\n{'*' * 12} start {'*' * 12}', sep='', end='\n')
    print(f'{date}')
    cur_year = int(date[:4])
    cur_month = int(date[5:7])
    cur_day = int(date[8:10])
    sec_month = 28
    counts = cur_day
    if is_leap_year(cur_year):
        sec_month += 1
    days = [0, 31, sec_month, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    for v_month in range(1, cur_month + 1):
        if v_month == cur_month:
            break
        else:
            print(f'{v_month}: {counts}')
            counts += days[v_month]
    print(f'{counts}')
if __name__ == '__main__':
    # bootstrap(input('请输入形如“2026-12-16”的年月日：'))
    bootstrap('2026-12-16')