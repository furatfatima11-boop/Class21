def matchword (words):
    ctr = 0
    lst = []
    for word in words:
        if len(word) > 1 and word[0]== word[-1]:
            ctr += 1
            lst.append(word)
    print("The list of word with the first and the last character is same\n",lst)
    return(ctr)
count = matchword(["abc","cfc","xyz","aba","1221"])
print("The number of words having the first and last character the same:",count)