"""Shared input normalization and separation of question answers."""

def normalize_word(value):
    return ''.join(char for char in value.lower() if char.isalpha())


def normalize_number(value):
    return ''.join(char for char in value if '0' <= char <= '9')


def number_indices(answers):
    return (3, 4, 5) if len(answers) == 14 else (3,) if len(answers) == 12 else ()


def normalize_answers(answers):
    indices = number_indices(answers)
    return [normalize_number(value) if index in indices else normalize_word(value)
            for index, value in enumerate(answers)]


def word_bank_from_answers(answers):
    indices = number_indices(answers)
    return tuple(word for index, value in enumerate(answers)
                 if index not in indices and (word := normalize_word(value)))
