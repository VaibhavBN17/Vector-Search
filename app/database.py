import psycopg2
import os

conn = psycopg2.connect(
    host="localhost",
    dbname="postgres",
    user="postgres",
    password="root",
    port=5432
)
