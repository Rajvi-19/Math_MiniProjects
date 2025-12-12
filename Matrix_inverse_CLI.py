#FUNCTIONS
#To form a matrix
def matrix(row,col):
	matrix=[]
	for i in range(1,row+1):
		row=[]
		for j in range(1,col+1):
			enter=int(input('Enter Elements in row:'))
			row.append(enter)	
		matrix.append(row)
	return matrix
	
#determinant for 2x2
def d_2(a):
	return (a[0]*a[3])-(a[1]*a[2])
	
#determinant for 3x3
def d_3(l):
		for i in range(0,len(l)):
			for j in range(0,len(l[i]),3):
				s=l[0][0]*((l[1][1]*l[2][2])-(l[1][2]*l[2][1]))
				d=l[0][1]*((l[1][0]*l[2][2])-(l[1][2]*l[2][0]))
				e=l[0][2]*((l[1][0]*l[2][1])-(l[1][1]*l[2][0]))
		return s-d+e
	
#getting adj for 3x3
def get(l1,c):
	l4=[]
	for i in range(len(c)):
		l3=[]
		l5=[]
		for j,k in enumerate(l1[0]):
			if i==j:
				continue
			else:
				l3.append(k)
		for j,k in enumerate(l1[1]):
			if i==j:
				continue
			else:
				l3.append(k)
		l4.append(d_2(l3))
	return l4
		
#MAIN	
#ask for order
order=input('Enter Order of Matrix\n[2x2 or 3x3]\n: ')

#splitting
if ((a:='x') in order) or ((a:='×') in order):
	v1=order.split(a)
else:
		print('Invalid Seprator!')
		
#2x2
if (b:='2') in v1:
		row,col=int(b),int(b)
		m=matrix(row,col)
		#determinant 2x2
		det_m=d_2(m)
		if det_m==0:
			print("A-¹ doesn't exist")
		else:
			#adj 2x2
			m[0][0],m[1][1]=m[1][1],m[0][0]
			b=str(m[0][1])
			c=str(m[1][0])
			if '-' in b:
				ch=b.replace('-','')
				m[0][1]=int(ch)
			else:
				ch='-'+b
				m[0][1]=int(ch)
			if '-' in c:
				ch=c.replace('-','')
				m[1][0]=int(ch)
			else:
				ch='-'+c
				m[1][0]=int(ch)
		#o/p
		print('\nMatrix:')
		for i in range(len(m)):
			A=[]
			for j in range(len(m[0])):
				e=(1/det_m)*m[i][j]
				A.append(e)
			print(A)

elif (b:='3') in v1:
	row,col=int(b),int(b)
	l=matrix(row,col)
	#determinant 3x3
	if (det_m3:=d_3(l))==0:
		print('\nA-¹ doesn\'t Exist')
	else:
		#adj 3x3
		l6=[]
		for i in l:
			l2=l.copy()
			b=l.index(i)
			d=l2.pop(b)
			done=get(l2,d)
			l6.append(done)
		# for transpose of adj
		l5=[[0 for i in range(len(l))] for j in range(len(l))]
			
		for i in range(len(l5)):
			for j in range(len(l5[0])):
				l5[j][i]=l6[i][j]
		#for multipling (1 nd -1)
			
		for i in range(1,len(l5)+1):
			for j in range(1,len(l5[0])+1):
				if (i+j)%2==0:
					l5[i-1][j-1]=l5[i-1][j-1]*(1)
				elif (i+j)%2!=0:
					l5[i-1][j-1]=(l5[i-1][j-1]*(-1))		
		#o/p 3x3
		print('\nMatrix:')
		for i in range(len(l5)):
			A=[]
			for j in range(len(l5[0])):
				e=round(((1/det_m3)*l5[i][j]),3)
				A.append(e)
			print(A)
	
		