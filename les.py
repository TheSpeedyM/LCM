numberlargest = int(input("Enter the large number for the lowest common multiple: "))
numbersmallest = int(input("Enter the smallest number for the lowest common multiple: "))

original_large = numberlargest
original_small = numbersmallest

while(numbersmallest):
    numberstore = numbersmallest
    numbersmallest = numberlargest % numbersmallest
    numberlargest = numberstore

lcm = (original_large * original_small) // numberlargest

print("the lowest common multiple of the numbers the user inputted is: ", lcm)