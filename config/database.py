from peewee import MySQLDatabase

database = MySQLDatabase(
    'todo_db',
    user='root',
    password='',
    host='localhost',
    port=3306
)

def connect_db():
    if database.is_closed():
        database.connect()
        print("Database connected successfully!")

def disconnect_db():
    if not database.is_closed():
        database.close()
        print("Database connection closed!")

def create_tables():   
    from models.task import Task
    database.create_tables([Task], safe=True)
    print("Table created successfully!")            