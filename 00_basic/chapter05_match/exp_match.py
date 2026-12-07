def bootstrap():
    day = 6

    match day:
        case 1 | 2 | 3 | 4 | 5:
            print("工作日")
        case 6 | 7:
            print("周末")
        case _:
            print("无效日期")

if __name__ == '__main__':
    bootstrap()