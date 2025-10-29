from pymongo import MongoClient
import datetime
MONGODB_URI="mongodb+srv://prakshisandhir37_db_user:YDjU0rSnNbucllxV@cluster0.dieior8.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"

from bson.objectid import ObjectId
client=MongoClient(MONGODB_URI)

db=client.Library
library_collection1=db.books


def insert_user(name,password,phone_num,email):
    db.users.insert_one({"Name":name, 
                         "Password":password,
                         "Phone_number":phone_num,
                         "Email":email})

def check_user(email_id,Password):
    pri=db.users.find_one({ "Email":email_id,
                       "Password":Password
    })
    if pri is None:
        return False
    else:
        return True
    
def get_user(email):
    info=db.users.find_one({"Email":email})
    return info

def top_3_books():
    top_3= db.books.find({}).limit(9)
    return list(top_3)

def search_book(book):
    results = list(db.books.find({
        "$or": [
            {"Title":   {"$regex": f"^{book}", "$options": "i"}},
            {"Author":  {"$regex": f"^{book}", "$options": "i"}},
            {"ISBN":    {"$regex": f"^{book}", "$options": "i"}}
        ]
    }))
    # print(results)
    return results

def search_by_category(Category):
    search_category=list(db.books.find({
        "Category": {"$in": Category}

    }))
    print(search_category)
    return search_category

def book_details(book_id):
    details = db.books.find_one({"_id":ObjectId(book_id)})
    # print(details)
    return details

def burrow_details(book_id, user_id):
    try:
        user_burrowed_books=list(db.borrow_details.find(
            {"user_id": ObjectId(user_id)},
            {"book_id": 1,"_id":0}
        ) )[0]["book_id"]
    except:
        user_burrowed_books = []
    if ObjectId(book_id) in user_burrowed_books:  
        return False
    burrow_detail = db.borrow_details.update_one(
        {"user_id": ObjectId(user_id)},
        {"$push": {"book_id": ObjectId(book_id)}},
        upsert=True  # create document if it doesn't exist
          )
    copy_index = db.books.find_one({"_id":ObjectId(book_id)})["Available Copies"]
    available_copies=int(copy_index[0])-1
    new_string=str(available_copies)+copy_index[1:]
    update_copy=db.books.update_one({"_id":ObjectId(book_id)}, {"$set":{ "Available Copies": new_string}})

    print(new_string)
    return burrow_detail

def burrowed_books(user_id):
    try:
        user_burrowed_books=list(db.borrow_details.find(
            {"user_id": ObjectId(user_id)},
            {"book_id": 1,"_id":0}
        ) )
        book_detail=[]
        # print(user_burrowed_books)
        for i in user_burrowed_books[0]["book_id"]:
            book_detail.append(book_details(i))
    except:
        return []
    return book_detail
    # print(user_burrowed_books)

def return_book(book_id,user_id):

    return_detail = db.borrow_details.update_one(
        {"user_id": ObjectId(user_id)},
        {"$pull": {"book_id": ObjectId(book_id)}}
          )
    copy_index = db.books.find_one({"_id":ObjectId(book_id)})["Available Copies"]
    available_copies=int(copy_index[0])+1
    new_string=str(available_copies)+copy_index[1:]
    update_copy=db.books.update_one({"_id":ObjectId(book_id)}, {"$set":{ "Available Copies": new_string}})

    print(new_string)
    return return_detail
