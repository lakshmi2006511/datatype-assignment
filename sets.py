# TASK1

python_students = {"Ravi", "Anu", "Sai", "Kiran", "Teja"}
sql_students = {"Sai", "Teja", "Rahul", "Anu", "Priya"}

both = python_students & sql_students
print("Both:", both)  


only_python = python_students - sql_students
print("Only Python:", only_python)  


only_sql = sql_students - python_students
print("Only SQL:", only_sql)  


either = python_students | sql_students
print("Either:", either)  


exactly_one = python_students ^ sql_students
print("Exactly one:", exactly_one)  

# Task2
team_a = {"Python", "SQL", "Git", "Docker"}
team_b = {"Java", "SQL", "AWS", "Git"}


common = team_a & team_b
print("Common:", common) 

only_a = team_a - team_b
print("Only A:", only_a)  


only_b = team_b - team_a
print("Only B:", only_b)  


all_skills = team_a | team_b
print("All skills:", all_skills)


team_a.add("Linux")
team_b.discard("Java")
print("Team A:", team_a) 
print("Team B:", team_b) 


# TASK3

amazon = {"Ravi", "Anu", "Kiran", "Sai", "Teja"}
flipkart = {"Sai", "Teja", "Rahul", "Priya", "Anu"}


both = amazon & flipkart
print("Both:", both)  


only_amazon = amazon - flipkart
print("Only Amazon:", only_amazon)  


only_flipkart = flipkart - amazon
print("Only Flipkart:", only_flipkart) 


all_customers = amazon | flipkart
print("All customers:", all_customers)

exactly_one = amazon ^ flipkart
print("Exactly one:", exactly_one)  




# TASK4
batch1 = {"Python", "Java", "C", "SQL"}
batch2 = {"Python", "Java", "React", "JavaScript"}


common = batch1 & batch2
print("Common:", common)  


only_batch1 = batch1 - batch2
print("Only Batch 1:", only_batch1)  


only_batch2 = batch2 - batch1
print("Only Batch 2:", only_batch2)  

is_subset = batch1.issubset(batch2)
print("Batch1 subset of Batch2?", is_subset)  

is_superset = batch2.issuperset(batch1)
print("Batch2 superset of Batch1?", is_superset)


# TASK5

day1 = {"user1", "user2", "user3", "user4", "user5"}
day2 = {"user3", "user4", "user5", "user6", "user7"}


returning = day1 & day2
print("Returning:", returning)  


only_day1 = day1 - day2
print("Only Day 1:", only_day1)  


only_day2 = day2 - day1
print("Only Day 2:", only_day2)  


all_visitors = day1 | day2
print("All visitors:", all_visitors)


exactly_one = day1 ^ day2
print("Exactly one day:", exactly_one)  