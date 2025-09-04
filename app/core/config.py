from dotenv import load_dotenv
import os
load_dotenv()

database_config = {
    "user": os.environ.get("DATABASE_USER"),
    "password": os.environ.get("DATABASE_PASSWORD"),
    "host": os.environ.get("DATABASE_HOST"),
    "port": os.environ.get("DATABASE_PORT"),
    "name": os.environ.get("DATABASE_NAME"),
}

test_database_config = {
    "user": os.environ.get("TEST_DATABASE_USER"),
    "password": os.environ.get("TEST_DATABASE_PASSWORD"),
    "host": os.environ.get("TEST_DATABASE_HOST"),
    "port": os.environ.get("TEST_DATABASE_PORT"),
    "name": os.environ.get("TEST_DATABASE_NAME"),
}