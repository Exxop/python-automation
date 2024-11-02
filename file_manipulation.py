

filename = input('Enter filename: ')

def read_file():
    """ Read from a file """
    try:
        with open(filename) as f:
            lines = f.read()
            print(lines)
    except(FileNotFoundError):
        print('Please, type in the correct file name')


def write_file():
    """ function to write to the end or append to new file"""
    try:
        with open(filename, 'a') as f:
            write = input('>>\n ')
            f.write(write)
    except(FileNotFoundError):
        print('Please, type in the correct file name')


def overwrite_file():
    """ function to to over write the old date on the file"""
    try:
        with open(filename, 'w') as f:
            write = input('\n>> ')
            f.write(write)
    except(FileNotFoundError):
        print('Please, type in the correct file name')


overwrite_file()
