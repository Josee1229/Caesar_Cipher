from intro_text import intro

print(intro)

def encode(msg,shift_no):
    ans = ''
    shift_no = shift_no % 26

    for i in msg:
        if i.isalpha():
            if i.islower():
                new_char = chr((ord(i) - ord('a') + shift_no) % 26 + ord('a'))
            else:
                new_char = chr((ord(i) - ord('A') + shift_no) % 26 + ord('A'))
            ans+=new_char
        else:
            ans+=i
    return ans



def decode(msg,shift_no):
    return encode(msg, -shift_no)

flag = True
while flag:
    choice = input("Type 'encode' to encrypt, type 'decode' to decrypt\n").lower()
    msg = input("Type your message\n")
    shift_no = int(input("Type the shift number\n"))

    if choice == 'encode':
         ans = encode(msg,shift_no)
         print(f"Here's the encoded result: {ans}")

    elif choice == 'decode':
        ans = decode(msg,shift_no)
        print(f"Here's the decoded result: {ans}")

    else:
        print('Please enter a valid input')

    newFlag = input("Type 'yes' if you want to go again. Otherwise type 'no'\n").lower()
    if newFlag == 'yes':
        flag = True
    else:
        flag = False


