from peewee import Model, AutoField, CharField, TextField
from datetime import datetime
from config.database import database

class BaseModel(Model):
    
    class Meta:
        database = database

class Task(BaseModel):
    id = AutoField(primary_key=True)
    title = CharField(max_length=200, null=False)
    description = TextField(null=True)
    status = CharField(max_length=20, default='pending') 

    class Meta:
        table_name = 'tasks'

    def __str__(self):
        return f"Task({self.id}, {self.title}, {self.status})"    
