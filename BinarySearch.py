def binarySearch (arr, target):
		
	low = 0
	high = len(arr) - 1

	while low <= high:
		middle = (low + high)//2

		if arr[middle] == target:
			return middle

		if arr[middle] < target:
			low = middle + 1 # It has to be on the right.
		else:
			high = middle - 1 # it has to be on the left.
		
	return -1

print(binarySearch([1, 3, 5, 7, 9, 11], 7))   # 3
print(binarySearch([5], 5))                   # 0
print(binarySearch([2, 4, 6, 8, 10], 10))     # 4
print(binarySearch([2, 4, 6, 8, 10], 7))      # -1
print(binarySearch([], 3))                    # -1


# Autocomplete Example
words = ["apple", "banana", "blueberry", "cherry", "grape", "green", "mango"]
fruits = ["banana", "banana", "banana", "cherry"]

def findStart(arr, startingWord):
	low = 0
	high = len(arr) - 1
	start = -1

	while low <= high:
		middle = (low + high)//2
		guess = arr[middle]

		#At or after: save it, go left. Too early: don't save, go right.
		if guess >= startingWord:
			start = middle
			high = middle - 1
		else:
			low = middle + 1 #if it comes before target, it cannot be the target so it sholdnt be saved as a starting index

	return start

def autocomplete(words, prefix):
	startIndex = findStart(words, prefix)
	results = []
	
	if startIndex == -1:
		return results

	for index in range(startIndex, len(words)):
		if not words[index].startswith(prefix):
			break
		else:
			results.append(words[index])
	return results

# So what I've learned from these two functions is one for find start What we're checking for is for the beginning range, so it's like.
# So it's like we're looking for where we can start From and possibly get every instance of what we're looking for the prefix. 
# If we happen to find the target that's best for us, depends on what the prefixes and then what auto complete does: It then checks each word from the range that we've selected, starting with. The starting index that startsWith returns.
#  It would include every occurrence that starts with the prefix. Inside the results array And if it's a forward, it only returns the full world in this results array 
# Fun stuff (written w voice typing im a bit lazy icl)


print(autocomplete(words, "b"))    # ['banana', 'blueberry']
print(autocomplete(words, "gr"))   # ['grape', 'green']
print(autocomplete(words, "m"))    # ['mango']
print(autocomplete(words, "d"))    # []
print(autocomplete(words, "z"))    # []
print(autocomplete(fruits, "banana"))   # should be 3 bananas, you get 2