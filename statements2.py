# Grading System
# marks=100
# 80 and 100 = A
# 70 and 80= B
# 60 and 50 = C 
# less than 50= Fail

marks= int(input('Enter your marks'))

if marks>80 and marks<=100:
    print('Grade is A')
elif marks>70 and marks<=80:
    print('Grade is B')
elif marks>60 and marks<=70:
    print('Grade is C')
elif marks>50 and marks<=60:
    print('Grade is D')
else: print('Grade is fail')






