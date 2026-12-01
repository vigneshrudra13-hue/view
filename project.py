from fastapi import FastAPI
from fastapi.params import Body
from pydantic import BaseModel
from random import randrange
from typing import Optional
app=FastAPI()

class post(BaseModel):
    title:str
    content:str
    active:bool=True
    rating:Optional[float]=None

my_posts=[{"title":"1","content":"ranking","id":1},{"title":"fav","content":"kl","id":2}]

@app.get("/posts")
def root():
    return {"heey"}

@app.get("/post")
def mc():
    return {"data":my_posts}

def find_post(id):
    for p in my_posts:
        if p["id"]==id:
            return p

@app.post("/posts")
def createpost(new_post:post):
    post_dict=new_post.model_dump()
    post_dict["id"] = randrange(0, 12832984)
    my_posts.append(post_dict)
    return {"data":post_dict}
#string input
@app.get("/posts/{id}")
def get_post(id:int):
    post=find_post(id)
    return {"about":post}
