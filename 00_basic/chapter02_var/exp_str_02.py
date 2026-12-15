def bootstrap():
    mine_info = {'name': 'kjf', 'age': 18, 'is_boy': True}
    print(mine_info)              # {'name': 'kjf', 'age': 18, 'is_boy': True}
    print(mine_info['name'])      # {'name': 'kjf', 'age': 18, 'is_boy': True}
    print(type(mine_info))        # <class 'dict'>

    mine_info['address'] = 'hn'   # 新增键值对
    mine_info['age'] = '30'       # 修改键值
    print('name' in mine_info)    # 是否包含某个键 True
    print(mine_info)
    print(f'mine_info')
    # {'name': 'kjf', 'age': '30', 'is_boy': True, 'address': 'hn'}

    print(f'\n{'*' * 12} 字典的遍历 {'*' * 12}', sep='', end='\n')

    # 字典的遍历
    for attr in mine_info:
        print(attr, mine_info[attr])

    print(f'\n{'-' * 12} {mine_info.items()} {'-' * 12}', sep='', end='\n')
    for attr, value in mine_info.items():
        print(attr, value)

    print(f'\n{'-' * 12} {mine_info.keys()} {'-' * 12}', sep='', end='\n')
    for attr in mine_info.keys():
        print(attr, mine_info[attr])

    print(f'\n{'-' * 12} {mine_info.values()} {'-' * 12}', sep='', end='\n')
    for value in mine_info.values():
        print(value)

    print(f'\n{'*' * 12} 字典的常用方法 {'*' * 12}', sep='', end='\n')

    god_info = {'name': 'god', 'age': 3, 'is_boy': True, 'address': 'hn'}

    god_info.pop('address')              # 删除某个键值对
    print(f'删除键值对address:{god_info}')

    god_info.update({'age': 18})         # 修改指定键的值
    print(f'修改指定键的值:{god_info}')

    god_info.popitem()                   # 出栈队尾一个
    print(f'出栈队尾一个:{god_info}')

    god_info.clear()                     # 清空
    print(f'清空字典:{god_info}')

if __name__ == '__main__':
    bootstrap()