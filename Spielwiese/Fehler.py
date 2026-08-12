try:
    a = 0
    b = 0
    c = a / b
except Exception as e:
    print(f"{type(e).__name__}: {e}")
print("Vielen Dank")