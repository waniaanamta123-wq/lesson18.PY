def matchwords(words):
    ctr=0
    lst=[]
    for word in words:
        if len(word)>1 and word[0]==word[-1]:
            ctr +=1
            lst.append(word)
    print("List of words with first and last characters same: \n",lst)
    return ctr
counter=matchwords(["cfc",'abc','123','ava','qiu','@&^@'])
print("number of words: ",counter)