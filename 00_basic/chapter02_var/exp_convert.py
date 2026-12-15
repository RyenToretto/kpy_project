def bootstrap(article):
    count_letter = []
    count_num = []
    count_other = []
    for each in article:
        if each.isdigit():
            count_num.append(each)
        elif each.isalpha():
            count_letter.append(each)
        else:
            count_other.append(each)
    print(f'输入了{len(article)}个: {article}')
    print(f'数字有{len(count_num)}个: {str(''.join(count_num))}')
    print(f'字母有{len(count_letter)}个: {str(''.join(count_letter))}')
    print(f'符号有{len(count_other)}个: {str(''.join(count_other))}')

if __name__ == '__main__':
    bootstrap(input('请输入'))