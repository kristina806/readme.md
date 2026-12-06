import pytest
from string_utils import StringUtils


string_utils = StringUtils()


# ==================== ТЕСТЫ ДЛЯ CAPITALIZE ====================

@pytest.mark.positive
@pytest.mark.parametrize("input_str, expected", [
    ("skypro", "Skypro"),
    ("hello world", "Hello world"),
    ("python", "Python"),
    ("123abc", "123abc"),  # Числа в начале не меняются
])
def test_capitalize_positive(input_str, expected):
    assert string_utils.capitalize(input_str) == expected


@pytest.mark.negative
@pytest.mark.parametrize("input_str, expected", [
    ("", ""),  # Пустая строка
    (" ", " "),  # Строка с пробелом
    ("SkyPro", "Skypro"),  # Проверка, что остальные буквы становятся строчными
])
def test_capitalize_negative(input_str, expected):
    assert string_utils.capitalize(input_str) == expected


# ==================== ТЕСТЫ ДЛЯ TRIM ====================

@pytest.mark.positive
@pytest.mark.parametrize("input_str, expected", [
    (" skypro", "skypro"),
    ("  hello world", "hello world"),
    ("skypro", "skypro"),  # Без пробелов
])
def test_trim_positive(input_str, expected):
    assert string_utils.trim(input_str) == expected


@pytest.mark.negative
@pytest.mark.parametrize("input_str, expected", [
    ("", ""),  # Пустая строка
    (" ", ""),  # Строка только из пробелов
    ("   ", ""),  # Несколько пробелов
])
def test_trim_negative(input_str, expected):
    assert string_utils.trim(input_str) == expected


def test_trim_with_none():
    """Проверка, что trim не обрабатывает None (ожидаем ошибку)"""
    with pytest.raises(AttributeError):
        string_utils.trim(None)


# ==================== ТЕСТЫ ДЛЯ CONTAINS ====================

@pytest.mark.positive
@pytest.mark.parametrize("string, symbol, expected", [
    ("SkyPro", "S", True),
    ("SkyPro", "U", False),
    ("04 апреля 2023", "апреля", True),  # Строка с пробелами
    ("", "", True),  # Пустая подстрока всегда содержится
])
def test_contains_positive(string, symbol, expected):
    assert string_utils.contains(string, symbol) == expected


@pytest.mark.negative
@pytest.mark.parametrize("string, symbol, expected", [
    ("SkyPro", "Z", False),
    ("", "a", False),
    (" ", " ", True),
])
def test_contains_negative(string, symbol, expected):
    assert string_utils.contains(string, symbol) == expected


def test_contains_with_none():
    """Проверка, что contains не обрабатывает None (ожидаем ошибку)"""
    with pytest.raises((AttributeError, TypeError)):
        string_utils.contains(None, "S")


# ==================== ТЕСТЫ ДЛЯ DELETE_SYMBOL ====================

@pytest.mark.positive
@pytest.mark.parametrize("string, symbol, expected", [
    ("SkyPro", "k", "SyPro"),
    ("SkyPro", "Pro", "Sky"),
    ("123", "2", "13"),
])
def test_delete_symbol_positive(string, symbol, expected):
    assert string_utils.delete_symbol(string, symbol) == expected


@pytest.mark.negative
@pytest.mark.parametrize("string, symbol, expected", [
    ("SkyPro", "Z", "SkyPro"),  # Символ не найден
    ("", "a", ""),
    (" ", " ", ""),
])
def test_delete_symbol_negative(string, symbol, expected):
    assert string_utils.delete_symbol(string, symbol) == expected


def test_delete_symbol_with_none():
    """Проверка, что delete_symbol не обрабатывает None (ожидаем ошибку)"""
    with pytest.raises((AttributeError, TypeError)):
        string_utils.delete_symbol(None, "S")
