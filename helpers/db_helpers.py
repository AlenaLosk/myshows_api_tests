import os

import psycopg
from psycopg.rows import dict_row
from psycopg import Connection, Cursor


class DBConnection:

    def __init__(self):
        self.connection: Connection | None = None
        self._host = os.getenv("DB_HOST", "localhost")
        self._port = os.getenv("DB_PORT", "5432")
        self._dbname = os.getenv("DB_NAME")
        self._user = os.getenv("DB_USER")
        self._password = os.getenv("DB_PASSWORD")

    def __enter__(self):
        self.connect()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is not None:
            self.connection.rollback()
        else:
            self.connection.commit()
        self.close()
        return False

    def connect(self):
        try:
            self.connection = psycopg.connect(
                host=self._host,
                port=self._port,
                dbname=self._dbname,
                user=self._user,
                password=self._password,
                autocommit=False,
                row_factory=dict_row
            )
        except psycopg.Error as e:
            raise ConnectionError(f"Не удалось подключиться к БД: {e}")

    def close(self):
        if self.connection and not self.connection.closed:
            self.connection.close()

    def execute(self, query, params=None) -> Cursor:
        cursor = self.connection.cursor()
        try:
            cursor.execute(query, params)
            self.connection.commit()
            return cursor
        except Exception as e:
            self.connection.rollback()
            raise e

    def executemany(self, query, params) -> Cursor:
        cursor = self.connection.cursor()
        try:
            cursor.executemany(query, params)
            self.connection.commit()
            return cursor
        except Exception as e:
            self.connection.rollback()
            raise e
