import heapq
import time

#counting sort
def countingsort(arr, exp):
    count = [0] * 10
    output = [0] * len(arr)

    for num in arr:
        index = (num // exp) % 10
        count[index] += 1

    for i in range(1, 10):
        count[i] += count[i - 1]

    for i in reversed(range(len(arr))):
        index = (arr[i] // exp) % 10
        output[count[index] - 1] = arr[i]
        count[index] -= 1

    for i in range(len(arr)):
        arr[i] = output[i]

#radix sort using counting sort
def radixsort(arr):
    if not arr:
        return            #if the list is empty, there is nothing to do
    maxnum = max(arr)       #find the largest number
    exp = 1                #start with least significant digit
    while maxnum // exp > 0:
        countingsort(arr, exp)
        exp *= 10        #move to the next digit

#bucket sort
def bucketsort(arr):
    if not arr:
        return          #nothing to sort if empty
    maxnum = max(arr)
    size = maxnum // 10 + 1           #size of each bucket
    buckets = [[] for _ in range(10)]    #create 10 empty buckets

    for num in arr:
        index = num // size
        buckets[index].append(num)

    arr.clear()
    for bucket in buckets:
        arr.extend(sorted(bucket))

#merge k sorted lists
def merge(lists):
    heap = []             #min-heap to jeep track of the smallest eleemnts
    result = []          #final merged sorted list

    for i, lst in enumerate(lists):                  #inititialize heap with the first element of each list
        if lst:                                       #only if list is not empty
            heapq.heappush(heap, (lst[0], i, 0))         #value, list index, element index


    #merge process
    while heap:
        num, whichlist, indexinlist = heapq.heappop(heap) #get the smallest item
        result.append(num)

        if indexinlist + 1 < len(lists[whichlist]):
            heapq.heappush(heap, (lists[whichlist][indexinlist + 1], whichlist, indexinlist + 1))

    return result


#check if list is sorted

def issorted(arr):
    for i in range(1, len(arr)):
        if arr[i-1] > arr[i]:
            return False
    return True


#read and split into 100 files
with open('rand1000000.txt', 'r') as infile:
    numbers = []
    for line in infile:
        numbers.extend(map(int, line.strip().split()))

chunksize = len(numbers) // 100 #size of each chunk
for i in range(100):
    chunk = numbers[i * chunksize : (i + 1) * chunksize] #slie the chunk
    with open(f'rand10000-{i+1}.txt', 'w') as f:
        f.write(' '.join(map(str, chunk)))      #save the chunk toa file

#read and sort
sortedsublists = []

for i in range(100):
    with open(f'rand10000-{i+1}.txt', 'r') as f:
        data = list(map(int, f.read().split()))     #read numbers
    
    if i < 50:
        radixsort(data) #first 50 files = radix sort
    else:
        bucketsort(data) #last 50 files =  bucket sort

    sortedsublists.append(data) #store the sorted sublist

#merge all sorted sublists to one fiile and measure time
startmerge = time.time()
finalsorted = merge(sortedsublists)
endmerge = time.time()

#save final output to a file to see if it is being sorted
with open('finalsortedoutput.txt', 'w') as f:
    for num in finalsorted:
        f.write(f"{num}\n")

#check if the final list is properly sorted
print("Final list is sorted correctly:", issorted(finalsorted))
print(f"Merge Time (O(n log k)): {endmerge - startmerge:.2f} seconds")
