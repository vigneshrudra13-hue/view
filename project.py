import enum

from fastapi import FastAPI
from fastapi.params import Body
from opentelemetry.trace import Status, StatusCode
from pydantic import BaseModel
from random import randrange
from typing import Optional
from fastapi import FastAPI, Response, status,HTTPException
app=FastAPI()

class Post(BaseModel):
    title:str
    content:str
    active:bool=True
    rating:Optional[float]=None

my_posts=[{"title":"1","content":"ranking","id":1},{"title":"fav","content":"kl","id":2}]

#@app.get("/posts")
# def root():
 #       return {"heey"}

@app.get("/post")
def mc():
    return {"data":my_posts}

def find_post(id):
    for p in my_posts:
        if p["id"]==id:
            return p

def find_ind(id):
    for i,p in enumerate(my_posts):
        if p['id']==id:
            return i


@app.post("/create",status_code=status.HTTP_201_CREATED)
def createpost(new_post:Post):
    post_dict=new_post.model_dump()
    post_dict["id"] = randrange(0, 12832984)
    my_posts.append(post_dict)
    return {"data":post_dict}
#string input
@app.get("/get/{id}")
def get_post(id:int,response:Response):
    post=find_post(id)
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post of {id} was not found")
    return {"about":post}

@app.delete("/delete/{id}",status_code=status.HTTP_204_NO_CONTENT)
def deletep(id:int):
    index=find_ind(id)
    if index is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post of {id} was not found")
    my_posts.pop(index)
    return Response(status_code=status.HTTP_204_NO_CONTENT)

