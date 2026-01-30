# Kacper Latkowski index 10173
def SprawdźNawiasy():
    napis = input()

    stack = []

    open_to_close = {
        '„': '”',
        '»': '«',
        '(': ')'
    }
    close_to_open = {v: k for k, v in open_to_close.items()}

    block_name = {
        '„': '„ ”',
        '»': '» «',
        '(': '( )'
    }

    errors = []

    for ch in napis:
        if ch in open_to_close:
            stack.append(ch)

        elif ch in close_to_open:
            if len(stack) == 0:
                errors.append(f"Zamknięcie bez otwarcia: {block_name[close_to_open[ch]]} (znak {ch})")
                continue

            top = stack.pop()
            expected_close = open_to_close[top]

            if ch != expected_close:
                errors.append(
                    f"Niepoprawne domknięcie: oczekiwano {expected_close} dla {block_name[top]}, a jest {ch}"
                )

    while len(stack) > 0:
        top = stack.pop()
        errors.append(f"Niedomknięty blok: {block_name[top]} (brak {open_to_close[top]})")

    if len(errors) == 0:
        print("OK")
        return True
    else:
        print("BŁĄD")
        for e in errors:
            print(e)
        return False


SprawdźNawiasy()