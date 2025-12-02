print("Sinh vien: Hoang Trong Khoi")
print("Ma so SV : 245752021610117")
print("###########################")
#################################
s = input("Enter a string: ")
d = {}

for ch in s:
    d[ch] = s.count(ch)

print(d)
