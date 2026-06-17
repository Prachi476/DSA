nums = [1,2,3,4,5]
rotate_count = 3 # no. of times array will roatate

"""Following function will rotate array to left direction with 3 count."""
def rotate_left(array,k):
    for _ in range(k):
        last_element = array[-1]
        for element in range(len(array)-1,0,-1):
            array[element] = array[element-1]
        array[0]=last_element
    return array

"""Following function will rotate array to right direction with 3 count."""
def rotate_right(array,k):
    for _ in range(k):
        first_element = array[0]
        for i in range(0,len(array)-1):
            array[i]=array[i+1]
        array[-1]=first_element
    return array

print(rotate_left(nums,rotate_count))
print(rotate_right(nums,rotate_count))
