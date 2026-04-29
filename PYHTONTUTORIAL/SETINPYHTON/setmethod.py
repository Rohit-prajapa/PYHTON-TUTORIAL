#set is mutable but set element is imutable

# collection={1,2,3,4,5,"hello","world"}
# print(collection)

# collection.add(9)
# print(collection)

# collection.remove(9)
# print(collection)

collection=set()
collection.add(1)
collection.add(2)
collection.add(3)

collection.add("rohit prajapati")
collection.add((1,2,3))
print(collection)

collection.remove("rohit prajapati")
print(collection)

collection.remove((1,2,3))
print(collection)

# collection.clear()
# print(collection)

collection.pop()
print(collection)