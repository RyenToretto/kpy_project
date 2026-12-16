def bootstrap():
    accounts = {
        'xiaohong': {
            'id': 1,
            'status': True,
            'username': 'xiaohong',
            'password': '123',
            'nickname': '小红',
            'age': 18
        },
        'xiaoming': {
            'id': 2,
            'status': True,
            'username': 'xiaoming',
            'password': '123',
            'nickname': '小明',
            'age': 30
        },
        'xiaohei': {
            'id': 3,
            'status': False,
            'username': 'xiaohei',
            'password': '123',
            'nickname': '小黑',
            'age': 20
        }
    }

    for i in range(3):
        u_name = input('请输入账号:')
        u_pwd = input('请输入密码:')

        exist_account = u_name in accounts
        right_account = exist_account and u_pwd == accounts[u_name]['password']
        right_account_state = right_account and accounts[u_name]['status']
        if right_account_state:
            print('登录成功')
            break
        elif exist_account and not right_account:
            print('密码错误')
        elif right_account and not right_account_state:
            print('账号异常')
        else:
            print('用户名不存在')

if __name__ == '__main__':
    bootstrap()