import palindrome

def longest_substr(str):
	n = len(str)
	longest = ""
	
	for i in range(n):
		for j in range(i+1, n+1):
			substr = str[i:j]
			if(palindrome.is_palindrome(substr) and len(substr) > len(longest)):
				longest = substr
	return longest;


str = input("Enter a string: ")
longest = longest_substr(str)
print(f"The longest palindromic substring of {str} is {longest}")
