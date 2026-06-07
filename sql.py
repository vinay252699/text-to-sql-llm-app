import sqlite3

## connect to sqlite
connection=sqlite3.connect("student.db")

## create a cursor object to insert record, create table, retrieve
cursor=connection.cursor()

## create the table
table_info="""
Create table STUDENT(NAME VARCHAR(25),CLASS VARCHAR(25), SECTION VARCHAR(25),MARKS INT);

"""

cursor.execute(table_info)

## Insert some more records

cursor.execute('''Insert into student values('Krish','Data Science','A','90')''')
cursor.execute('''Insert into student values('Sudhanshu','Data Science','B','100')''')
cursor.execute('''Insert into student values('Darius','Data Science','A','86')''')
cursor.execute('''Insert into student values('Vikash','Devops','A','50')''')
cursor.execute('''Insert into student values('Dipesh','Devops','A','35')''')

## Display all the records 
print("The inserted records are")

data=cursor.execute('''Select * from student''')

for row in data:
    print(row)

## Close the connection

connection.commit()
connection.close()