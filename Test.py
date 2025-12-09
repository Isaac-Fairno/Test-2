import random

def insertionSort():
    nlist = [5,14,6,48,22,17,30]
    for index in range(1,len(nlist)):
        current = nlist[index]
        index2 = index

        while index2 > 0 and index2 < nlist[index2-1]:

            index2 = nlist[index2-1]
            index2 = index2 -1
    nlist[index2]= current
    print(nlist)
insertionSort()

def bubbleSort():
    nlist = [5,14,6,48,22,17,30]
    print(nlist)
    n = len(nlist)-1
    swap = True
    for x in range(0,n):
        
        while swap == True and n > 0:
            
            swap = False
            if nlist[x] > nlist[x+1]:
                temp = nlist[x]
                nlist[x+1] = nlist[x]
                nlist[x] = temp
                swap = True
    n = n-1
    print(nlist)
bubbleSort()



def binarySearch():
    nlist = [2,4,7,12,18,22,34]
    term = int(input("Enter a search term"))
    found = False
    count = 0
    first = 0
    last = len(nlist)-1

    while found == False and (first>=last):
        mid = (first+last)//2

        if term == nlist[mid]:
            count+=1
            found = True
        elif term > nlist[mid]:
            count+=1
            first = mid+1

        elif term < mid:
            count+=1
            last = mid-1
    if found == True:
        print(f"{term} has been found at index point {nlist.index(term)} in {count} attempts")
    else:
        print(f"{term} not found in all {count} attempts")
binarySearch()

def linearSearch():
    nlist = [1,3,21,12,27,11]

    term = int(input("Enter a term"))

    found = False

    for x in range(len(nlist)-1):
        if term == nlist[x]:
            found = True

    if found == True:
        print("Found")
    else:
        print("Not found")
linearSearch()
    




        
    




    
    
