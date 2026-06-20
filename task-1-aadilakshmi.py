import string

#initialization
password=input("Enter password: ")
total=0

#conditions
length= len(password)>=8
if length:
    total+=1
else:
    print("Password should be minimum 8 characters long.")    

upper=any(char.isupper() for char in password)
if upper:
    total+=1
else:
    print("Password should contain atleast one uppercase letter.")

lower=any(char.islower() for char in password)
if lower:
    total+=1
else:
    print("Password should contain atleast one lowercase letter.")

symbol=any(char in string.punctuation for char in password)
if symbol:
    total+=1
else:
    print("Password should contain atleast one symbol.")

digit=any(char.isdigit() for char in password)
if digit:
    total+=1;
else:
    print("Password should contain atleast one number.")

#password strength
if total ==5:
    print("Strong password!")   
elif 3<= total <=4 :
    print("Medium password!")    
else:
    print("Weak password!")         




