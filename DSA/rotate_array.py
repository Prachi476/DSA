nums = [1,2,3,4,5]
rotate_count = 3

def rotate_list(list_1,k):
    for _ in range(k):
        last_element = list_1[-1]
        for element in range(len(list_1)-1,0,-1):
            list_1[element] = list_1[element-1]
        list_1[0]=last_element
        print(list_1)

rotate_list(nums,rotate_count)