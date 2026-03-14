from sqlmodel import SQLModel, Field, create_engine

class User(SQLModel, table=True):
    id: int|None = Field(default=None, primary_key=True)
    name: str
    age: int
