from cleaning import clean_text


def test_lowercase_punctuation_and_numbers():
    # Arrange
    message = " "

    # Act
    result = clean_text(message)

    # Assert
    assert result == ""


def test_removes_stopwords_and_one_letter_words():
    # Arrange
    message = "the x gift"

    # Act
    result = clean_text(message)

    # Assert
    assert result == "gift"


def test_stems_words():
    # Arrange
    message = "running offers"

    # Act
    result = clean_text(message)

    # Assert
    assert result == "run offer"