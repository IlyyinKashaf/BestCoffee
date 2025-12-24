import MySQLdb
import os

def get_db_connection():
    try:
        connection = MySQLdb.connect(
            host=os.getenv(
                "DB_HOST",
                "maamooooon.mysql.pythonanywhere-services.com"
            ),
            user=os.getenv(
                "DB_USER",
                "maamooooon"
            ),
            passwd=os.getenv(
                "DB_PASSWORD",
                "mamoon123"
            ),
            db=os.getenv(
                "DB_NAME",
                "maamooooon$best-coffee"
            )
        )
        return connection
    except Exception as e:
        print("Database connection error:", e)
        return None
