def head(count) :
    if count == 0:
        return

    print ("Welcome to SRU")
    head(count-1)

head(5)  