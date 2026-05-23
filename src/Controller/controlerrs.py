from fastapi import HTTPException
from src.Config.db import user_collection, monoDb
from src.auth.auth import hash_password,verify_password, createToken

async def registerUser(user):
    user_exist = await user_collection.find_one(
        {"email":user.email}
    )
    if user_exist:
        raise HTTPException(404,detail="User already exist")
    hashed = hash_password(user.password)
    newUser = {
        "name": user.name,
        "email": user.email,
        "password": hashed
    }
    user_collection.insert_one(newUser)

    return {"message":"User Registered"}

# ===== login ====
async def login(user):
    userExist = await user_collection.find_one({
        "email":user.email
    })
    if not userExist:
        raise HTTPException(404,detail="User not Exist")
    is_valid = verify_password(
        user.password,
        userExist["password"]
    )
    if not is_valid:
        raise HTTPException(401, detail="Invalid Password")
    token = createToken({
        "_id":str(userExist["_id"]),
        "email":userExist["email"]
    })
    return {
        "token":token
    }