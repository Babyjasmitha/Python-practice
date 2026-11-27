number = "1234-5678-9012-3456-7890"
#this is a string and the indexing starts from 0 ... so number(0) is 1
print(number[0])
#if i want only first 4 numbers to print there are 2 ways 
#[start:end:step] this is the syntax
print(number[0:4])
print(number[ :4])
#to print nxt 4 numbers
print(number[4:8]) # remember its 0 indexing so it includes the start but excludes the end
print(number[5:9])
#step to print the numbers in a pattern 
print(number[ : :3])
#to reverse the whole string its -1
print(number[ : :-1])