API_SERIES_STATUS_TO_DB_MAPPING = {
    "Смотрю": "watching",
    "Посмотрел": "watched",
    "Буду смотреть": "will_watch"
}

DB_MAPPING_STATUS_TO_API_SERIES = {value: key for key, value in API_SERIES_STATUS_TO_DB_MAPPING.items()}