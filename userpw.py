#!/usr/bin/env python
"""
This application manages a set of users who join the system 
with a login name and password. Once established, existing users
can return as long as they remember their login and password.
New users cannot create an entry with someone else's
login name.

"""

db = {}

def newuser():
    """ create a new user """
    prompt = 'login desired: '
    while 1:
        name = input(prompt)
        if name in db:
            prompt = 'name taken, try another: '
            continue
        else:
            break
    pwd = input('passwd: ')
    db[name] = pwd
    print(f'Account, {name} created successfully.')

def olduser():
    """ This function verify user's logs 
    before they are logged into the system
    """
    name = input('login: ')
    pwd = input('passwd: ')
    passwd = db.get(name)
    if str(passwd) == pwd:
        # print('User logged in succcessfully')
        pass
    else:
        print('login incorrect')
        return
    print(f'welcome back, {name}')
       
def showmenu():
    """ This is the main menu function for the application """
    prompt = """
(N)ew User Login
(E)xisting User Login
(Q)uit
Enter choice: """

   

    done = 0
    while not done:
        chosen = 0
        while not chosen:
            try:
                choice = input(prompt)[0]
               # print(f'yped: {choice}')
            except (EOFError):
                choice = 'q'
                # print(f'You picked {choice}')
            print(f'You picked {choice}')
            if choice.lower() not in 'neq':
                print('invalid option, try again')
            else:
                chosen = 1
        if choice == 'q':
            done = 1
        elif choice == 'n':
            newuser()
        elif choice == 'e':
            olduser()
    
if __name__ == '__main__':
    showmenu()