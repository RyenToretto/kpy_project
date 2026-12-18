def bootstrap():
   try:
       a_num = int(input('请输入一个数字'))
       print(10/a_num)
   except ZeroDivisionError as err:
       print(err)
       print('除数不能为0')
   except Exception as err:
       print(err)
       print('请输入一个数字')
   else:
       print('完美')
   finally:
       print('程序完成~')

if __name__ == '__main__':
    bootstrap()