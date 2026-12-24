list_A = [18, 25, 32, 37, 40]

def tim_kiem_nhi_phan(list, num):
    length = len(list)
    left = 0
    right = length - 1
    while left <= right:
        mid = (left + right) // 2
        if list[mid] == num:  
            return mid
        if list[mid] < num:
            left = mid + 1
        else: right = mid - 1

print("Vị trí tìm được là: ", tim_kiem_nhi_phan(list_A, 32))

