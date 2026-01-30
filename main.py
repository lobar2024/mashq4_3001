s = input().replace(" ", "")
eng = s[0]
m = 0

for ch in s:
    if s.count(ch) > m:
        m = s.count(ch)
        eng = ch

print(eng, m)
