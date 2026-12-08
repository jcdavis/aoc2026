import argparse

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('file')
    args = parser.parse_args()

    with open(args.file) as file:
        password = file.readline().strip().split(' ')[1]
        start = int(file.readline().strip().split(' ')[2])
        length = int(file.readline().strip().split(' ')[2])
        i = 0

        while len(password) < start + length:
            password += password[i:i+i+1][::-1]
            i += 1
            # print(password)

        print(password[start - 1: start - 1 + length])

if __name__ == "__main__":
    main()