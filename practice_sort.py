my_list = [21,32,45,67,12,67,55,66]
n = len(my_list)
for i in range (n-1):
    for j in range(n-i-1):
        if my_list[j] > my_list[j+1]:
            my_list[j] , my_list[j+1] = my_list[j+1] , my_list[j]
print("sorted list:", my_list)