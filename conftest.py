import subprocess

from dotenv import load_dotenv

load_dotenv()

pytest_plugins = [
    "fixtures.db_fixtures",
    "fixtures.api_fixtures"
]

def pytest_addoption(parser):
    parser.addoption(
        "--allure-report",
        action="store_true",
        default=False,
        help="Сгенерировать отчёт в формате HTML в директорию allure-report",
    )

def pytest_sessionfinish(session):
    if session.config.getoption("--allure-report"):
        try:
            subprocess.call([
                "allure", "generate", "allure-results", "--clean", "-o", "allure-report", "--single-file"
            ])
            subprocess.call(["allure", "open", "allure-report"])
        except Exception as e:
            print(f"Ошибка при генерации Allure-отчёта: {e}")
