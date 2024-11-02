import os

# filename = input('Enter filename: ')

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


def write_multiple_lines():
    """ This method takes a list of strings as input and write each string as a separate line to the file"""
    try:
        with open(filename, 'w') as f:
            write = input('\n>> ')
            f.writelines(write)
    except(FileNotFoundError):
        print('Please, type in the correct file name')
    except PermissionError:
        print('Permission denied to access the file.')
    except IOError:
        print('An error ocuured while performing file operations.')


"""determine the current position of the file pointer within a file, we use the tell() method - returns the current file position as an integer"""
# with open('file.txt', 'r') as file:
#     position = file.tell()
#     print(f"Current position: {position}")


""" seek() method allows us to move the file pointer to a specific position within the file """
# with open('file.txt', 'r') as file:
#     file.seek(7)  # Move the pointer to the 7th byte position on the file
#     data = file.read()
#     print(data)



""" Renaming and deleting files"""

# current_name = 'file.txt'
# new_name = 'file_new.txt'
# os.rename(current_name, new_name)

# import os
# file_to_delete = 'delete.txt'
# os.remove(file_to_delete)


""" Create a directory using the os module."""
# directory_name = 'new_directory'
# os.mkdir(directory_name)

"""Nagivate through directories """
# directory_path = r"\Users\USER\vscode_projects"
# os.chdir(directory_path)


""" List files in directory"""

# directory_path = r"\Users\USER\vscode_projects"
# files = os.listdir(directory_path)
# for file in files:
#     print(file)


""" Get the absolute path of the directory where your current script is located"""
current_dir = os.path.dirname(os.path.abspath(__file__))
print(current_dir)

# construct relative path or add a new file to the current working directory 
relative_path = "data"
absolute_path = os.path.join(current_dir, relative_path)

if not os.path.exists(absolute_path):
    os.makedirs(absolute_path)

file_path = os.path.join(absolute_path, 'new.txt')
print(file_path)