#linear searching
position = -1
def search(list, n):
    i = 0

    while i < len(list):
        if list[i] == n:
            globals() ['position'] = i
            return True;
        i = i + 1
    return False

list = [1,2,3,4,5,6,7,8,9]
n = 3

if search(list,n):
    print("found at", position + 1)
else:
    print("not found")

#binary searching
pos = -1

def search_binary(binary_array, n):

    l = 0
    u = len(binary_array)-1

    while l <= u:
        middle = (l+2) // 2

        if binary_array[middle] == n:
            globals() ['pos'] = middle
            return True
        else:
            if binary_array[middle] < n:
                l = middle;
    else:   
        u = middle;

binary_array = [4,7,8,12,45,99]
n = 45

if search_binary(binary_array, n):
    print("found at", pos + 1)
else:
    print("not found")