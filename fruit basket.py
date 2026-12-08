#part 1: create two fruit baskets as sets 
basket1={"apple","banana","grape","blueberry","apple"}
basket2={"blueberry","grape","kiwi","apricot"}
print("basket 1:",basket1)
print("basket 2:",basket2)

#part 2: add a new fruit to basket1
basket1.add("orange")
print("basket 1 after adding orange:",basket1)

#part 3:find fruits comman yo boath baskets
comman_fruits = basket1.intersection(basket2)
print("fruits in both baskets:",comman_fruits)

#part 4: create an array of fruit counts using array module
import array as arr
fruit_counts= arr.array('i',[3,5,4,2])
print("fruit count array:", fruit_counts)

#part 5:add  new fruit counts to array
fruit_counts.insert(0,1)
fruit_counts.append(6)
print("fruit count after adding items:",fruit_counts)

#part6:count how many times number four appears in the array
count_of_4 = fruit_counts.count(4)
print("number of times 4 appears:", count_of_4)

#part 7:reverse the order of the fruits counts array
fruit_counts.reverse()
print("revesed fruit counts array:",fruit_counts)

#part 8: print the final class fruit basket organizer summary
print(" ")
print("======CLASS FRUIT ORGANIZER======")
print("basket 1:",basket1)
print("basket 2:",basket2)
print("shared fruits:",comman_fruits)
print("fruit counts:",fruit_counts)
print("==================================")