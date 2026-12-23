#  strings 
# 
name = "dev rathore "
college = """ Gla university"""
far = '17 kms are far'
# immutable 
# name[0] = "t" give error
name  = "tev"

#indexing is possible  
x = "python "
print(x[4])
print(x[3])

# negative indexing is possible
word = "PYTHON"

print(word[-1])  # N
print(word[-2])  # O
print(word[-6])  # P

# supports slicing 
# string[start:stop:step]
print(word[0:4])
print(word[-1:2])
print(word[::-1])

#concentanations is happens 
print(name + college)

# repitaions is heppens 
print("dev"*3)

# irations is happning 
loop = "avengers dooms days"
for i in loop:
    print(i)

# for length
name = "Python"

print(len(name))

# multiline string
fame = """dflskjdflfsd
sdfko;fdl;kdfsl;
dffdk'ffdl;
fds;'dfldfdfs;'
fdl;dsf;ldsf;ldfs;ldfs
fd;lsdf;pslfsd;ldfs"""
print(fame)
























