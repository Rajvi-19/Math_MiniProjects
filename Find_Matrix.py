#use os also and time module
order=input("Row×Col:")
if "x" in order:
	row=int(order.split('x')[0])
	col=int(order.split('x')[1])
elif "×" in order :
	row=int(order.split('×')[0])
	col=int(order.split('×')[1])
else:
	raise TypeError('Invalid Seprator!')


eq=input("Example:[2i+4j]\nEnter Equation:")

def calc(v1,op,v2):
	if op=='+':
		return v1+v2 
	elif op=='-':
		return v1-v2
	elif op=='/':
		return v1/v2
	elif op=='*' :
		return v1*v2
	else:
		raise TypeError("Invalid Operator!")
	
def get(eq,a,b):
	l1=["+",'-',"/","*"]
	for i in l1:
		if i in eq:
			sep=eq.partition(i)
	
	for part in sep:
		if 'i' in part:
			i_value=int(part.partition('i')[0])*a
			
		elif 'j' in part:
			j_value=int(part.partition('j')[0])*b
			
		else:
			operator=part
			
			
	if 'i' in sep[0]:
		return calc(i_value,operator,j_value)
		
	elif 'j' in sep[0]:
		return calc(j_value,operator,i_value)
	else:
		raise TypeError ('Not a Valid input!')
		
		


l_col=[]
for i in range(1,row+1):
	l_row=[]
	for j in range(1,col+1):
		a=get(eq,i,j)
				
		l_row.append(a)
	print(l_row)
