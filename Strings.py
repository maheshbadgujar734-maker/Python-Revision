#Question No:1 Strings Method
# text="programming"
# print(len(text))
# print("First character:",text[0])
# print("Last character:",text[-1])
# print("String Until the 4 character:",text[:4])
# print("uppercase:",text.upper())
# print("String Reverse:",text[::-1])

#Question 2:Advanced String Methods(Replacement,Counts,etc)
s=" I Love Java "
print(s.strip())
new_s=s.replace("Java","Python")
print(new_s.count("o"))
print(new_s[8:])
print("love" in new_s)