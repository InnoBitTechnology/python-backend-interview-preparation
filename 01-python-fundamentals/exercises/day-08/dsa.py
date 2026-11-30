def first_uniq(t):
    freq = {}
    for ch in t:
        if ch in freq:
            freq[ch] += 1
        else:
            freq[ch] = 1
    for key,value in freq.items():
        if value == 1:
            return key
    return None
        

t =input()
print(first_uniq(t))