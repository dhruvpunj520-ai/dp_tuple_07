t=(23,"dhruv",38,34,"python")
print("Orignal tuple: ",t)

t1=list(t)
t1[2]=22

t=tuple(t1)

print("Modified tuple: ",t)

        
