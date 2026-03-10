import random
from http import HTTPStatus
from pytest_check import check
import jsonschema
import pytest
import allure
from config.api_config import URL
from data.ratings_set import RATINGS
from data.series_dict import DICT_1_SERIES, DICT_3_SERIES, DICT_5_SERIES
from fixtures.api_fixtures import api_session
from helpers.file_helpers import load_yaml


@allure.suite("API Тесты получения сериала(ов)")
class TestMyShowsGet:
    @allure.title("Получение списка сериалов")
    @allure.description("Проверка ответа на GET-запрос в части статус-кода, количества записей и соответствию схеме")
    @allure.feature("GET /series")
    @pytest.mark.smoke
    @pytest.mark.parametrize("add_exact_number_of_series_in_db", [
        ("three_series.sql", DICT_3_SERIES,),
        ("one_series.sql", DICT_1_SERIES,),
        ("", None,)
    ], indirect=True)
    def test_series_get__schema(self, api_session, add_exact_number_of_series_in_db):
        count_str = add_exact_number_of_series_in_db[0]
        with allure.step(f"Отправка GET-запроса на {URL}"):
            response = api_session.get(URL)
            body = response.json()
        with allure.step("Проверка ответа"):
            with allure.step("Проверка кода ответа"):
                assert response.status_code == HTTPStatus.OK
            with allure.step(
                    f"Проверка, что количество записей ({len(body)}) совпадает с ожидаемым ({count_str})"):
                assert len(body) == count_str
            with allure.step("Валидация ответа по схеме response_list_series_get.yml"):
                template = load_yaml("series_list.yml")
                jsonschema.validate(body, template)
            if count_str != 0:
                body_dict = {item["name"]: item for item in body}
                for s in add_exact_number_of_series_in_db[1]:
                    assert s["name"] in body_dict.keys()
                    assert s["photo"] == body_dict[s["name"]]["photo"]
                    assert s["rating"] == body_dict[s["name"]]["rating"]
                    assert s["review"] == body_dict[s["name"]]["review"]
                    assert s["status"] == body_dict[s["name"]]["status"]


@allure.suite("API Тесты обновления сериалов")
class TestMyShowsPut:
    TEST_CASES = [
        ("name", "Какой-то новый фильм"),
        ("photo", "https://avatars.mds.yandex.net/get-ott/13074011"),
        ("rating", 5),
        ("status", "will_watch"),
        ("review", "Потом расскажу")
    ]

    @allure.title("Обновление поля у сериала")
    @allure.description("Проверка успешного обновления различных полей сериала через PUT-запрос")
    @allure.feature("PUT/series/{id}")
    @pytest.mark.smoke
    @pytest.mark.parametrize("field, new_value", TEST_CASES, ids=["name", "photo", "rating", "status", "review"])
    def test_series_put__schema(self, api_session, field, new_value, add_1_series_and_returning_columns, db):
        added_series_dict = add_1_series_and_returning_columns
        added_series_dict[field] = new_value
        added_series_id = added_series_dict["id"]
        with allure.step(f"Отправка PUT-запроса на /{added_series_id} с обновлением поля '{field}'"):
            response = api_session.put(
                f"{URL}/{added_series_id}",
                body=added_series_dict
            )
        with allure.step("Проверка ответа"):
            with allure.step("Проверка кода ответа"):
                assert response.status_code == HTTPStatus.OK, \
                    f"Запрос PUT/{added_series_id} вернул {response.status_code}"

            with allure.step(f"Поле '{field}' обновилось на '{new_value}'"):
                body = response.json()
                assert body[field] == new_value, \
                    f"Поле '{field}' не обновилось: ожидалось {new_value}, получено {body[field]}"
