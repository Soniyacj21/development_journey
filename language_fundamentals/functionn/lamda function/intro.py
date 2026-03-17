"""
Anonymous function with single expression
syntax
   variable_name=lambda p1,p2..:expression

"""
add_num=lambda n1,n2:n1+n2
print(add_num(10,20))

sub=lambda n1,n2:n1-n2
print(sub(10,3))

cube= lambda n:n**3
print(cube(3))

odd_or_even=lambda n : "even" if n%2==0 else "odd"
print(odd_or_even(11))

is_positive= lambda n :n>0 
print(is_positive(-9))