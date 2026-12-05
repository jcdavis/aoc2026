import argparse

def do_press(button: str, current: int) -> int:
    if button == "[bksp]":
        return current // 10
    elif button == "[oct]":
        octstr = ""
        if current == 0:
            return 0
        while current > 0:
            digit = current % 8
            octstr = str(digit) + octstr
            current //= 8

        return int(octstr)
    elif button.startswith("[*"):
        return current * int(button[2:len(button)-1])
    elif button.startswith("[/"):
            return current // int(button[2:len(button)-1])
    elif "->" in button:
        # assuming single digits
        start = button[1]
        end = button[4]
        res = ""
        for d in str(current):
            if d == start:
                res += end
            else:
                res += d
        return int(res)
    else:
        # Append, assume single digit
        return current*10 + int(button[1])


def dfs(buttons: list[str], current: int, presses: int, results: set[int]) -> None:
    if presses == 0:
        results.add(current)
        return
    for button in buttons:
        dfs(buttons, do_press(button, current), presses - 1, results)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('file')
    args = parser.parse_args()
    with open(args.file) as file:
        buttons = file.readline().split()
        results = set()
        for i in range(0, 4):
            dfs(buttons, 0, i, results)

    print(sum(results))

if __name__ == "__main__":
    main()