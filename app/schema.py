from pydantic import BaseModel

class Post(BaseModel):
    caption: str
    url: str
    file_type: str
    file_name: str

class PostResponse(BaseModel):
    id: str
    caption: str
    url: str
    file_type: str
    file_name: str

