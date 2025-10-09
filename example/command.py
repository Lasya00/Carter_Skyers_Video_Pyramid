#
# STUDENTS NEED TO ADD CODE HERE
# Students need to add code in this module and change any functions as needed.
#

# STUDENTS WILL PROBAbLY NEED TO IMPORT THESE TWO MODULES
# import config
# import video


from config import logger


color_requests = []

def handle_print(pyramid):
    print()
    print('print a pyramid')
    print()

def is_number(input_string):
    try:
        int(input_string)
        return True
    except ValueError:
        return False

def handle_color(pyramid):
    level, row ,col, r, g, b = 0, 0, 0, 0, 0, 0

    print('Enter a level from 0-3: ', end='')
    cmd = input()
    while not (is_number(cmd) and int(cmd) >= 0 and int(cmd) <=3):
        logger.error('ERROR: invalid level entered.')
        print('Enter a level from 0-3: ', end='')
        cmd = input()    
    level = int(cmd)

    max_rows = (2 ** level) - 1
    print('Enter row,col from (0,0) to (' + str(max_rows) + ',' + str(max_rows) + '): ',end='')
    cmd = input()
    row, col = map(int, cmd.split(','))
    while not (row >= 0 and row <= max_rows and col >= 0 and col <= max_rows):
        logger.error('ERROR: invalid row/col entered.')
        print('Enter row,col from (0,0) to (', max_rows,',',max_rows,'): ',end='')
        cmd = input()
        row, col = map(int, cmd.split(',')) 
    print(row, col)


def handle_execute(pyramid):
    print()
    print('executing the pyramid')
    print()


def handle(pyramid, cmd):
    if cmd == 'p':
        handle_print(pyramid)
    elif cmd == "c":
        handle_color(pyramid)
    elif cmd == "e":
        handle_execute(pyramid)
    elif cmd == 'q':
        return
    else:
        logger.error('ERROR: command not implemented')
