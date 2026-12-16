def bootstrap():
    accounts = [
        {
            'id': 1,
            'status': True,
            'username': 'xiaohong',
            'password': '123',
            'nickname': '小红',
            'age': 18
        },
        {
            'id': 2,
            'status': True,
            'username': 'xiaoming',
            'password': '123',
            'nickname': '小明',
            'age': 30
        },
        {
            'id': 3,
            'status': False,
            'username': 'xiaohei',
            'password': '123',
            'nickname': '小黑',
            'age': 20
        }
    ]

    for i in range(3):
        u_name = input('请输入账号:')
        u_pwd = input('请输入密码:')
        for each_account in accounts:
            right_name = each_account['username'] == u_name
            right_pwd = each_account['password'] == u_pwd
            right_state = each_account['status']
            if right_name:
                if right_pwd:
                    if right_state:
                        print('登录成功')
                        break
                    else:
                        print('账号异常')
                else:
                    print('密码错误')
                break
        else:
            print('用户不存在')

if __name__ == '__main__':
    bootstrap()