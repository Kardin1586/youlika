s='hello, 遥操作'

print(s[0])
print(s[-1])
print(s[7])

print(s[:5])
print(s[7:])
print(s[7:9])
print(s[::2])
print(s[1:10:2])

print(len(s))

print(s.find('作'))
print(s.find('z'))
print('hel' in s)

print(s.replace('hello','你好'))

# 分割与连接
print(s.split(','))
print('niz?kkk?sd'.split('?'))
print('@'.join(['zzz','hhh','...']))
print('\n'.join(['ajhkdsfgk','666fdsfg']))

name='Kardin 姚'
print('我是 {}'.format(name))
print(f'你好，{name}')

myList=[1,2,3,4,2]
myList.remove(2)
print(myList)   # 只会删除第一个值为2的元素

myList2=[3454,765,3543,65]
del myList2[2]  # 删除索引为2的元素
print(myList2)

myList3=[1,2,3,4]
myList4=myList3[1:3] #切片操作
print(myList3,'\n',myList4)

stu={'name':'Kardin','school':'USTC'}
stu2=dict(name='cxd',school='CASIA')
print(stu['name'])
print(stu.get('hh'))
print(stu.get('school'))
print(stu2['name'])

stu['grade']='2'
stu['school']='加里墩'
# 若有则更新，否则新建 setdefault
stu2.setdefault('grade', '2')
print(stu2['grade'])
# 利用 get() 先尝试获取值，不存在则用默认值，再重新赋值
stu2['hobby'] = stu2.get('hobby', 'running')
stu2['hobby'] = stu2.get('hobby', 'gg error') # 在字典赋初值为0时常用
print(stu2['hobby'])

del stu['grade']
print(stu)

class Person:
    def __init__(self,name: 'str'):
        self.name=name
    def greet(self, person: 'Person'):
        print(f'我是 {self.name}, 我要欢迎 {person.name}')

p1=Person('Kardin')
p2=Person('Doro')
p1.greet(p2)

age=2
if age>18 and age<=25:
    print("teen")
if age<18 or age>60:
    print('not teen')

with open('text.txt','w+',encoding='utf-8') as f:
    f.write('庆历四年春，\n')
    f.write('藤子金哲守巴陵郡。\n') # 此时指针在文件末尾
    f.seek(0)
    print('w+: line1=',f.readline().strip())
    print('w+: line2=',f.readline().strip())

with open('text.txt','r',encoding='utf-8') as f:
    content=f.read().strip()
    print(content)

f=open('有里卡.txt','w',encoding='utf-8')
f.write('hi,有里卡')
f.close()

f=open('有里卡.txt','r',encoding='utf-8')
content=f.read()
f.close()
print(content)

