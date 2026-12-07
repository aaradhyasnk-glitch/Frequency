test_dict = {"Codingal": 2 , "is": 2 , "best":1}
print ("Oringinal dictionary : ", test_dict)

K = 2 

frequency = 0 

for key in test_dict : 
    if test_dict[key]== K:
        frequency+=1

print ("The frequency is : ", frequency)