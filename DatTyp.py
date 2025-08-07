#list
a = ["abc","def",1,2,3]
print(a)
#tuples are immutable. Tuples cannot be modified after it is created.
tup1 = ('Green', 'For')
print("\nTuple with the use of String: ", tup1)

#Set is an unordered collection of data types that is iterable, mutable, and has no duplicate elements.
s1 = set("GreenYellowBrown")
print("Set with the use of String: ", s1)
# loop through set
for i in s1:
    print(i, end=" ")
# check if item exist in set
print("G" in s1)
'''
Values in a dictionary can be of any datatype and can be duplicated,
whereas keys can’t be repeated and must be immutable.
'''

d = {1: 'Green', 'color': 'white', 3: 'Brown'}
print(d)

# Accessing an element using key
print(d['color'])
# Accessing a element using get
print(d.get(3))

