def missingNumbers(nums):
	n =  len(nums)
	register =  set()
	for x in range(n+1):
		register.add(x)
	
	for y in range(len(nums)):
		register.remove(nums[y])

	print(register)
	return register.pop()
		
	

missingNumbers([3, 0, 1])