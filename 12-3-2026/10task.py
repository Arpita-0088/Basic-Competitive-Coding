name = 'ARPITA'
for i in name:
    print(i) #i=1/2/3/4/5/6/7

name = 'ARPITA'
data = ['A','E','I','O','U']
vowel =0
con =0
for i in name:
       if i in data:
              vowel +=1
              
       else:
              con +=1
print('vowel count:', vowel)
print('consonent count:', con)


s = 'programming'
duplicates=[]
for i in s:
       if name.count(s) > 1 and s not in duplicates:
        duplicates.append(s)

print("Duplicate characters:", duplicates)

