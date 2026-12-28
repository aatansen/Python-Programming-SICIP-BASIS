# 5.7 Exception chaining with raise ... from
try:
    try:
        int("abc")
    except ValueError as error:
        raise RuntimeError("Could not convert the value.") from error
except RuntimeError as error:
    print("Error:", error)
    print("Original cause:", error.__cause__)
