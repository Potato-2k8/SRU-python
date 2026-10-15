def saving(n) :
   if n == 0:
      return 0
   else:
      return n*10 + saving(n-1)
   
total_days = int(input("No of days to save money : "))
result = saving(total_days)
print("Total savings : ", result)