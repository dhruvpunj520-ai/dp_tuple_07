t=(23,56,34,98,16)
print("Orignal tuple: ",t)
t1=list(t)
del t1[3]
t=tuple(t1)
print ("New tuple: ",t)
