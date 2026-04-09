a = 'A'

print(chr(ord(a)+1))


name = 'Sanyam'

converted_name = ''

for i in name:
    converted_name = converted_name + chr(ord(i)+1)

print(converted_name)

print(ord('s'))
print(ord('a'))
print(ord('s') -  ord('a'))
print((ord('s') -  ord('a') + 27) % 26)