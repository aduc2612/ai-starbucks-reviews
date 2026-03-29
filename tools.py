from langchain.tools import tool
import json
import uuid

DATABASE_FILE = "data.json"

def read_json(file_path):
    with open(file_path, 'r') as file:
        data = json.load(file)

    return data

def write_json(file_path, updated_data):
    with open(file_path, 'w') as file:
        json.dump(updated_data, file)
    return True

def generate_id():
    return str(uuid.uuid4())

@tool
def add_trip(title: str, date : str=""):
    """
    Use this to add a new place to the list.
    Returns the ID of the created trip if successful, else return False.
    Parameters:
    - title: name of the place
    - date: date to go to the place. Can be empty
    """
    if not title:
        return False
    new_id = generate_id()
    new_trip = {
        "id": new_id,
        "title": title,
        "date": date,
    }
    database = read_json(DATABASE_FILE)
    database.append(new_trip)
    write_json(DATABASE_FILE, database)
    return new_id

@tool
def get_trips() -> list:
    """
    Use this to retrieve all places in the list. 
    Always call this before updating or deleting to get the correct IDs.
    Returns the database in list format
    """
    database = read_json(DATABASE_FILE)
    return database

@tool
def update_trip(trip_id : str, **updates) -> bool:
    """
    Use this to update information about a trip
    Returns True if the action is successful, else False
    """
    database = read_json(DATABASE_FILE)
    if len(database) == 0:
        return False
    for i in range(len(database)):
        if database[i]['id'] != trip_id:
            continue
        allowed_fields = {"title", "date"}
        for key, value in updates.items():
            if key in allowed_fields:
                database[i][key] = value
        return write_json(DATABASE_FILE, database)
    return False

@tool
def delete_trip(trip_id : str) -> bool:
    """
    Deletes a trip given its unique integer ID.
    Returns True if successful, else returns False
    """
    database = read_json(DATABASE_FILE)
    for i in range(len(database)):
        if database[i]['id'] != trip_id:
            continue
        del database[i]
        return write_json(DATABASE_FILE, database)
    return False