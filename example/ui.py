#
# STUDENTS NEED TO ADD CODE HERE
# Students need to add code in this module and change any functions as needed.
#

# menu constants
MENU_CHOICE = {
    'c': {
        'name': 'Color',
        'description': 'Color tint a square'
    },
    'e': {
        'name': 'Execute',
        'description': 'Execute the color tint(s), over operation(s), and play the video'
    },
    'p': {
        'name': 'Print',
        'description': 'Print the pyramid'
    },
    'q': {
        'name': 'Quit',
        'description': 'Quit'
    },
}


def print_banner():
    print("-" * 30)
    print("Carter Skyers Video Squares")
    print("-" * 30)
    print()


def print_menu():
    print('commands:')
    print()
    print("cmd\tName\tDescription")
    print("-" * 4 + "\t" + "-" * 4 + "\t" + "-" * 30)
    for cmd in MENU_CHOICE:
        #print(f'\t{cmd}')
        print(f'{cmd}\t{MENU_CHOICE[cmd]['name']}\t {MENU_CHOICE[cmd]['description']}')
    print()


def input_menu_command():
    is_cmd = False
    while not is_cmd:
        print('Enter a command: ', end='')
        cmd = input()
        if cmd in MENU_CHOICE:
            is_cmd = True
        else:
            print(f'ERROR: \'{cmd}\' is not a valid command')
            print()
            cmd = None
    return cmd
