from pydantic import BaseModel 

class Todomodel(BaseModel):
    title : str 
    completed : bool

 