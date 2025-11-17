#student_grade={'ram':'c','shyam':'A+','hari':'B','sita':'A+'}
#result=list(student_grade.values()).count('A+')
#print(result)#ORD=TO COUNT SKE VALUE
fruits_name='orange'
result=fruits_name.maketrans('oR','AA')
print(fruits_name.translate(result))

username='.........laxman kc.........'
step1=username.split()
print(step1)
print(''.join(step1))

#using maketrans()
#+97798000000
#phone_number='+97798000000'
#print(phone_number.startswith('+977'))
#image='image1.png'
#print(image.endswith('.jpg'))

# replace method()
#list=['ram','shaym','gita']
#append extend insert
#list[0]='shyam'
#print(list)
input='I love south indian movies'
step1=input.title()
step2=step1.split()
print(step2)
print(' '.join(step2[::-1]))


username=' Laxman devKota '
step1=username.split()
print(step1)
print('_'.join(step1))

username='lakpaxxtamah286@hmail.com'
result=username.replace('@hmail.com',"")
print(result)

username='ram'
result=username.replace('a',"@")
print(result,"0##9")

username='lakpaxxtamah286.@hmail.com'
result=username.replace('@hmail.com',"")
print(result)
result=username.replace('.@hmail.com',"")
print(result)

username='+977 9849-241-223'
result=username.maketrans('-'," ")

print(username.translate(result))


