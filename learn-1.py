# L = [ ['APPLE' ,'GOOGLE','MICROSOFT','' ],['JAVA','PYTHON','RUBY','PHP'],['ADAM','BART','BOB']]
# # print(L[2][2]);
# age = 20
# if age>= 18:
#     print('you age is ',age)
#     # print('adult')//list是一种有序的集合，可以随时添加和删除其中的元素。另一种有序列表叫元组：tuple。tuple和list非常类似，但是tuple一旦初始化就不能修改，比如同样是列出同学的名字：

# h= float(input('please input your height'))
# w= float(input('please input your weight'))
# bmi = (w/(h*h))
# if bmi<=18.5:
#     print('过轻')
# elif 18.5<=bmi<25:
#     print('正常')
# elif 25<=bmi<28:
#     print('过重')
# elif 28<=bmi<32:
#     print('肥胖')
# else:
#     print



#  score ='B'
# if score == 'A':
#     print('score is A.')
# elif score == 'B':
#     print('score is B.')
# elif score == 'c':
#     print('score is C.')
#  else:print('invalid score.')

# score ='B'
# match score:
#     case 'A':
#         print('score is A.')
#     case 'B':
#         print('score is B.')
#     case 'C':
#         print('score is C.')
#     case _:
#         print('score is ???.')


#
# L = ['Bart','Lisa','Adam']
# for name in L :
#     print('hello!',name)


# n=1
# while n <=100:
#     if n>10:
#         break
#     print(n)
#     n=n+1
# print('END')

# n = 1
# while n <= 100:
#      if n > 10:  # 当n = 11时，条件满足，执行break语句
#         break  # break语句会结束当前循环
#      print(n)
#      n = n + 1
# print('END')



# 在Python中，定义一个函数要使用def语句，依次写出函数名、括号、括号中的参数和冒号:，然后，在缩进块中编写函数体，函数的返回值用return语句返回。
# 在Python交互环境中定义函数时，注意Python会出现...的提示。函数定义结束后需要按两次回车重新回到>>>提示符下：
# print(abs(100))
# abs(-20)
# abs(12.34)
# abs(1,25)
# abs(a)



# print(hex(255))
# print(hex(1000))
# def my_abs(x):
#     if x >= 0:
#         return x
#     else:
#         return -x
#
# print(my_abs(-99))


# 在Python交互环境中定义函数时，注意Python会出现...的提示。函数定义结束后需要按两次回车重新回到>>>提示符下：

# def nop():
#     pass


# def quadratic(a,b,c):
#     if b*b-4(a*c)>=0:      待做
#         print()
#

#  L[0:3]
# ['Michael', 'Sarah', 'Tracy']//L[0:3]表示，从索引0开始取，直到索引3为止，但不包括索引3。即索引0，1，2，正好是3个元素。


# append() 是列表的内置方法，专门用于在列表末尾添加新元素，不会覆盖原有元素，而是让列表长度增加 1。

#
# L1 = ['Hello', 'World', 18, 'Apple', None]
# L2 = [x.lower() for x in L1 if isinstance(x,str ) ]
# print(L2)
#

# [对元素的处理 for 临时变量 in 要遍历的对象 (if 筛选条件)]
#
# def fib(max):
#     n,a,b=0,0,1
#     while n<max:
#         print(b)
#         a,b=b,a+b
#         n=n+1
#     return 'done'
# m= int(input("输入数字"))
# print("\n")
# fib(m)
# #
#
