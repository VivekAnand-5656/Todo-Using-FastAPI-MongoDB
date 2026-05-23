from fastapi import APIRouter, HTTPException, Request, Depends
from src.Models.TodoModel import Todomodel
from src.Models.usermodel import LoginSchema, RegisterSchema
from src.Controller import controlerrs
from src.Config.db import monoDb, user_collection
from bson import ObjectId
from bson.errors import InvalidId
from authlib.integrations.starlette_client import OAuth
import os
from src.Dependency.check import get_current_user

userroutes = APIRouter(prefix="/user",tags=["User"])

taskCollections = monoDb["dailytask"]

# ==== OAuth Setup =====
oauth = OAuth()
oauth.register(
    name="google",
    client_id =os.getenv("GOOGLE_CLIENT_ID"),
    client_secret = os.getenv("GOOGLE_CLIENT_SECRET"),
    server_metadata_url="https://accounts.google.com/.well-known/openid-configuration",
    client_kwargs={
        "scope": "openid email profile"
    }
)

@userroutes.get("/loginauth")
async def login(request:Request):
    redirect_uri = request.url_for("auth")
    return await oauth.google.authorize_redirect(
        request,
        redirect_uri
    )
@userroutes.get("/auth")
async def auth(request: Request):

    token = await oauth.google.authorize_access_token(request)

    user = token.get("userinfo")

    return {
        "User": user
    }

# ===== Register =====
@userroutes.post("/register")
async def register(user:RegisterSchema):
    return await controlerrs.registerUser(user)

# ===== Login =====
@userroutes.post("/userlogin")
async def loginUser(user:LoginSchema):
    return await controlerrs.login(user)
# === Profile 
@userroutes.get("/profile")
async def myProfile(user = Depends(get_current_user)):
    return user

@userroutes.get("/")
def home():
    return {
        "msg": "This is Practice Set"
    }


@userroutes.post("/createdata", response_model=Todomodel)
async def createData(body: Todomodel,user = Depends(get_current_user)):

    result = await taskCollections.insert_one(
        body.model_dump()
    )

    return body


@userroutes.get("/getdata")
async def getData():

    data = await taskCollections.find().to_list(length=None)

    for item in data:
        item["_id"] = str(item["_id"])

    return data


@userroutes.get("/getByID/{id}")
async def getById(id: str):

    try:

        data = await taskCollections.find_one(
            {"_id": ObjectId(id)}
        )

        if not data:
            raise HTTPException(
                status_code=404,
                detail="Data not found"
            )

        data["_id"] = str(data["_id"])

        return data

    except InvalidId:

        raise HTTPException(
            status_code=400,
            detail="Invalid MongoDB ID"
        )

@userroutes.delete("/delete/{id}")
async def deleteById(id:str):
    try:
        data = taskCollections.delete_one({
            "_id":ObjectId(id)
        })

        if not data:
            raise HTTPException(404,detail="Task not found")
        return {
            "msg":"Task Deleted"
        }
    except Exception as e :
        print(f"Error :- {e}")

@userroutes.put("/updateById/{id}")
async def updateById(id:str,body:Todomodel):
    try:
        data = await taskCollections.find_one({
            "_id":ObjectId(id)
        })
        if not data:
            raise HTTPException(404,detail="Task not exist")
        await taskCollections.update_one(
            {"_id":ObjectId(id)},
            {
                "$set":body.model_dump(exclude_unset=True)
            }
        )
        updateData = await taskCollections.find_one({
            "_id":ObjectId(id)
        })
        updateData["_id"] = str(updateData["_id"])
        return {
            "Updated Data ":updateData,
            "Msg":"Task Updated Successfully"
        }
    except Exception as e:
        print(f"Error:- {e}")