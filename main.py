from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from database import connect_to_database

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://samdelhaye.nl", "https://www.samdelhaye.nl"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class TestMessage(BaseModel):
    name: str
    email: str

@app.get("/")
def root():
    return {"status": "ok!", "service": "sppr_project"}

@app.post('/test')
def testPost(message: TestMessage):
    connection = None
    cursor = None

    try:
        connection = connect_to_database()

        cursor = connection.cursor()

        sql = """
            INSERT INTO test_messages (name, email)
            VALUES (%s, %s)
            """

        values = (message.name, message.email)

        cursor.execute(sql, values)

        connection.commit()

        return {
            "success": True,
            "message": "Data successfully inserted!",
            "inserted_id": cursor.lastrowid,
            "data": {
                "name": message.name,
                "email": message.email
            }
        }

    except Exception as error:
        if connection:
            connection.rollback()

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()