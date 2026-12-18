def bootstrap():
   try:
       pwd = input('请输入你的密码')
       if len(pwd) < 8:
           raise Exception('密码长度必须大于等于8')
   except Exception as err:
       print(err)

if __name__ == '__main__':
    bootstrap()