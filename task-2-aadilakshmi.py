"""
shift=3

text=input("Enter the text to be encrypted: ").upper()
n=len(text)

for i in text:
    ciph= chr((ord(i) - 65 + shift)%26 + 65)
    if ciph=="W":
        ciph=" "
    print(ciph,end="")
print() 


text1=input("Enter the text to be decrypted: ").upper()
for i in text1:
    back= chr((ord(i) - 65 - shift)%26 + 65)
    if back=="Q":
        back=" "
    print(back,end="")
print() 
"""

shift=int(input("Enter shift value: "))%26
text=input("Enter the text to be encrypted: ").upper()
enc=""
dec=""

for i in text:
    if "A"<= i <= "Z":  
        enc+= chr((ord(i) - 65 + shift)%26 + 65)
    else:
        enc+= i     
print("Encrypted text: ",enc)

text1=input("Enter the text to be decrypted: ").upper()
for i in text1:
    if "A"<= i <= "Z":  
        dec+= chr((ord(i) - 65 - shift)%26 + 65)
    else:
        dec+= i     
print("Decrypted text: ",dec)
    
print() 