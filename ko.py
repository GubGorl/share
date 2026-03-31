dic1 = {1:'ติ๋ม', 2:'รัก', 3:'มาก', 4:'ถูก', 5:'สุด', 6:'เหนือหล้าใต้ฟ้า', 7:'จงเจริญ', 8:'เลิศ', 9:'แว่น',0:'โปโล'}

order = list(map(int, input().split()))

output = ''
for i in order:
    output += dic1[i] + ' '

print(output.strip())