from fastapi import APIRouter, HTTPException
from src.Models.TodoModel import Todomodel
from src.Utills.db import monoDb
from bson import ObjectId
from bson.errors import InvalidId

userroutes = APIRouter()

taskCollections = monoDb["dailytask"]


@userroutes.get("/")
def home():
    return {
        "msg": "This is Practice Set"
    }


@userroutes.post("/createdata", response_model=Todomodel)
async def createData(body: Todomodel):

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