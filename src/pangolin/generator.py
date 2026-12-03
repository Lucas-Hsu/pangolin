"""Word-based password generation without GUI dependencies."""
import secrets

from .answers import normalize_number, normalize_word, number_indices

SYMBOLS = "!@#$%^&*(){}[]?/=-,.><|\\"
DEFAULT_DIGITS = (7, 11, 67, 222, 1010)


def digit_bank_from_answers(answers):
    return tuple(number for index in number_indices(answers)
                 if (number := normalize_number(answers[index])))


def generate(word_bank, digit_bank=DEFAULT_DIGITS, minimumLength=16,
             needUppercase=True, needDigits=True, needSymbols=True):
    """Choose words, vary whole-word case, and attach only requested extras."""
    if isinstance(minimumLength, bool) or not isinstance(minimumLength, int):
        raise ValueError('Minimum length must be a whole number.')
    if not 1 <= minimumLength <= 256:
        raise ValueError('Minimum length must be between 1 and 256.')
    words = tuple(clean for word in word_bank if isinstance(word, str)
                  and (clean := normalize_word(word)))
    if not words:
        raise ValueError('Complete Set Up with at least one word before generating a password.')
    digits = ()
    if needDigits:
        digits = tuple(str(digit) for digit in digit_bank)
        if not digits or any(not value or any(c not in '0123456789' for c in value) for value in digits):
            raise ValueError('Enter favorite numbers containing digits only in Set Up.')
    random = secrets.SystemRandom()
    parts = []
    length = 0
    while length < minimumLength:
        word = secrets.choice(words)
        parts.append(word)
        length += len(word)
    if needUppercase:
        eligible = [index for index, word in enumerate(parts) if any(c.isupper() for c in word.upper())]
        if not eligible:
            cased_words = [word for word in words if any(c.isupper() for c in word.upper())]
            if not cased_words:
                raise ValueError('Uppercase requires a word with letters that have uppercase forms.')
            parts.append(secrets.choice(cased_words))
            eligible = [len(parts) - 1]
        for index in random.sample(eligible, 1 + secrets.randbelow(len(eligible))):
            word = parts[index]
            capitalized = word[0].upper() + word[1:]
            parts[index] = (capitalized if secrets.randbelow(2) == 0
                            and any(c.isupper() for c in capitalized) else word.upper())
            parts[index] = ''.join(char for char in parts[index] if char.isalpha())
    if needDigits:
        for index in random.sample(range(len(parts)), 1 + secrets.randbelow(min(5, len(parts)))):
            number = secrets.choice(digits)
            parts[index] = number + parts[index] if secrets.randbelow(2) else parts[index] + number
    if needSymbols:
        for index in random.sample(range(len(parts)), 1 + secrets.randbelow(min(3, len(parts)))):
            symbol = secrets.choice(SYMBOLS)
            parts[index] = symbol + parts[index] if secrets.randbelow(2) else parts[index] + symbol
    random.shuffle(parts)
    return ''.join(parts)
