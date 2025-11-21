#input a word
text = str(input("Enter a string: "))

# Reverse String
# using step value as -1 to inerate in reverse
revText = text[::-1]
text = revText

print("Reverse of Given String is:")
print(text)