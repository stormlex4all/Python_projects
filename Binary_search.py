
def find_number(list, target, startIndex = 0):
    length = len(list)
    
    if(length == 0):
        f'{target} does not occur in the list'
        
    i = length//2
    mid = list[i]

    if (target == mid):
        return f'{target} occurs in the list at index: {i + startIndex}'
    
    if (target < mid):
        return find_number(list[:i], target, startIndex)
    
    if (target > mid):
        return find_number(list[length-i::], target, length-i)

def binary_search():
    list = [5, 13, 19, 24, 28, 33, 45, 52, 61, 70, 84, 96]
    target = int(input('Enter target number: '))
    print(find_number(list, target))

binary_search()