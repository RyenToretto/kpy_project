def bootstrap():
    s1 = set([1, 4, 2, 3, 4])                # {1, 2, 3, 4}
    print(s1)

    s2 = set([1, 4, 3, 2, 4])                # {1, 2, 3, 4}
    print(s2)

    s3 = set((1,2,3))                        # {1, 2, 3}
    print(s3)

    s4 = set('123')                          # {'3', '2', '1'}
    print(s4)

    s5 = set({'name': 'kjf', 'age': 18 })    # {'is_boy', 'age', 'name'}
    print(s5)

    s1 = {1, 2, 3}
    print(1 in s1)  # True
    print(len(s1))  # 3
    print(min(s1))  # 1    注意：只支持纯数字的集合
    print(max(s1))  # 3    注意：只支持纯数字的集合

    s1.update({2, 3, 4, 3})  # {1,2,3,4}
    s1.add(5)  # {1,2,3,4,5}

    s2 = {4, 5, 3, 6}
    print(s1 & s2)  # 交集 {3,4}
    print(s1 | s2)  # 并集{1,2,3,4,5,6}

if __name__ == '__main__':
    bootstrap()