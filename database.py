import _mysql_connector

def connect_to_database():
    return _mysql_connector.connect(
        host='localhost',
        user='root',
        password='',
        database='spprproject'
    )