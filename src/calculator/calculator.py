class Calculator(object):
    _instance = None

    # -----------------------
    # Convert any input to a number
    # -----------------------
    def _to_number(self, x):
        # Already an int or float
        if isinstance(x, (int, float)):
            return x

        # Remove spaces
        if isinstance(x, str):
            x = x.strip()

        # Try integer/float
        try:
            return int(x)
        except:
            pass
        try:
            return float(x)
        except:
            pass

        # Single-digit English
        english = {
            "zero": 0, "one": 1, "two": 2, "three": 3, "four": 4,
            "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9
        }

        # German
        german = {
            "null": 0, "eins": 1, "zwei": 2, "drei": 3, "vier": 4,
            "fuenf": 5, "funf": 5, "sechs": 6, "sieben": 7, "acht": 8, "neun": 9
        }

        # Spanish
        spanish = {
            "cero": 0, "uno": 1, "dos": 2, "tres": 3, "cuatro": 4,
            "cinco": 5, "seis": 6, "siete": 7, "ocho": 8, "nueve": 9
        }

        # Russian Cyrillic
        russian = {
            "ноль": 0, "один": 1, "два": 2, "три": 3, "четыре": 4,
            "пять": 5, "шесть": 6, "семь": 7, "восемь": 8, "девять": 9
        }

        # Chinese digits
        chinese = {
            "零": 0, "一": 1, "二": 2, "三": 3, "四": 4,
            "五": 5, "六": 6, "七": 7, "八": 8, "九": 9
        }

        # Roman numerals
        roman = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}

        # Check dictionaries
        low = x.lower()
        if low in english: return english[low]
        if low in german:  return german[low]
        if low in spanish: return spanish[low]
        if low in russian: return russian[low]
        if x in chinese:   return chinese[x]

        # Roman numerals
        if all(ch.upper() in roman for ch in x):
            return self._roman_to_int(x)

        # Unknown: error
        raise ValueError(f"Cannot convert {x} to a number.")

    # Roman numeral parser
    def _roman_to_int(self, s):
        roman = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
        total = 0
        prev = 0
        for ch in reversed(s.upper()):
            val = roman[ch]
            if val < prev:
                total -= val
            else:
                total += val
            prev = val
        return total

    # -----------------------
    # Arithmetic operations
    # -----------------------

    def add(self, a, b):
        return self._to_number(a) + self._to_number(b)

    def sub(self, a, b):
        return self._to_number(a) - self._to_number(b)

    def mul(self, a, b):
        return self._to_number(a) * self._to_number(b)

    def div(self, a, b):
        return self._to_number(a) / self._to_number(b)

    # -----------------------
    # Prime factorization
    # -----------------------
    def factorize(self, n):
        num = int(self._to_number(n))
        result = []
        d = 2
        while d * d <= num:
            while num % d == 0:
                result.append(d)
                num //= d
            d += 1
        if num > 1:
            result.append(num)
        return result

    def __init__(self):
        pass
