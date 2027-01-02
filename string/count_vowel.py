# count vowel letter

name="Python"
count=0
for i in range(len(name)):
    if name[i]=="a" or name[i]=="A":
        count+=1
    elif name[i]=="e" or name[i]=="E":
        count+=1
    elif name[i]=="i" or name[i]=="I":
        count+=1
    elif name[i]=="o" or name[i]=="O":
        count+=1
    elif name[i]=="u" or name[i]=="U":
        count+=1
    else:
        pass
print(f"total vowel letters are:{count}")
vowel=0
print("\nAlternative method:")
for i in name:
    if i in "aeiouAEIOU":
        vowel+=1
print(f"\ntotal vowel letters are:{vowel}")        
