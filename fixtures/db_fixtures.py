import os
import allure
import pytest
from config.db_config import SERIES_TABLE_NAME
from data.db_mapping import DB_MAPPING_STATUS_TO_API_SERIES
from data.series_dict import DICT_1_SERIES, DICT_3_SERIES
from helpers.db_helpers import DBConnection
from helpers.file_helpers import load_sql


@pytest.fixture
def db():
    database = DBConnection()
    database.connect()
    yield database
    database.close()


@pytest.fixture
@allure.title(f"Добавление серии '{DICT_1_SERIES[0]["name"]}' и удаление из базы данных '{os.getenv("DB_NAME")}'")
def add_1_series_and_returning_columns(db):
    with db:
        with allure.step(f"Удаление серии с названием '{DICT_1_SERIES[0]["name"]}'"):
            db.execute(f"DELETE FROM {SERIES_TABLE_NAME} WHERE name = '{DICT_1_SERIES[0]["name"]}'")
        with allure.step(f"Добавление серии {DICT_1_SERIES[0]["name"]}"):
            sql_query = load_sql("one_series.sql")
            series_dict = db.execute(sql_query).fetchone()
            yield series_dict
        series_id = series_dict["id"]
        with allure.step(f"Удаление серии с id = {series_id}"):
            db.execute(f"DELETE FROM {SERIES_TABLE_NAME} WHERE id IN ({series_id})")


@pytest.fixture
@allure.title(f"Добавление серии(й) с последующей очисткой таблицы '{SERIES_TABLE_NAME}'")
def add_exact_number_of_series_in_db(db, request):
    with allure.step(f"Очистка таблицы '{SERIES_TABLE_NAME}' перед добавлением серии(й)"):
        db.execute(f"TRUNCATE TABLE {SERIES_TABLE_NAME}")
    row_count = 0
    with allure.step(f"Добавление серии(й) из файла '{request.param[0]}'"):
        if hasattr(request, "param") and request.param[0]:
            sql = load_sql(request.param[0])
            response = db.execute(sql).fetchall()
            row_count = len(response)
    yield row_count, request.param[1]
    with allure.step(f"Очистка таблицы '{SERIES_TABLE_NAME}'"):
        db.execute(f"TRUNCATE TABLE {SERIES_TABLE_NAME}")


@pytest.fixture
@allure.title(f"Добавление 5 серий с последующей очисткой таблицы '{SERIES_TABLE_NAME}'")
def add_film_and_cleanup_db(db):
    with allure.step(f"Очистка таблицы '{SERIES_TABLE_NAME}' перед добавлением серии(й)"):
        db.execute(f"TRUNCATE TABLE {SERIES_TABLE_NAME}")
    with allure.step(f"Добавление серий"):
        sql = load_sql("five_series.sql")
        db.execute(sql)
    yield
    with allure.step(f"Очистка таблицы '{SERIES_TABLE_NAME}'"):
        db.execute(f"TRUNCATE TABLE {SERIES_TABLE_NAME}")
