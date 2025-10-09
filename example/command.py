#
# STUDENTS NEED TO ADD CODE HERE
# Students need to add code in this module and change any functions as needed.
#

# STUDENTS WILL PROBAbLY NEED TO IMPORT THESE TWO MODULES
# import config
# import video


from config import logger
import re

color_requests = []

def is_colored(level, row, col):
    for rec in color_requests:
        if ((level == rec['level']) and (row == rec['row']) and (col == rec['col'])):
            return True
    return False

def is_colors_found(level):
    for rec in color_requests:
        if ((level == rec['level'])):
            return True
    return False


def dump_color_requests():
    for rec in color_requests:
        print(f'Level:', rec['level'],  'row:',rec['row'],  'col:',rec['col'],  'r:',rec['r'],  'g:',rec['g'],  'b:',rec['b'])

def handle_print(pyramid):
    print()
    #print('print a pyramid')

    #for clr in colors:
    #    print clr{'level'}

    for level in range(0,4):
        print()
        print("-------------- Level " + str(level) + " Video Squares ----------")
        num_rows = 2 ** level
        num_cols = num_rows

        #Print matrix
        print("Row/Col\t\t", end='')
        for row in range(0,num_rows):
            print(str(row) + '\t', end='')
        print()

        for row in range(0,num_rows):
            print("       \t", end='')
            print(str(row) + '\t', end='')
            for col in range(0,num_cols):
                if (is_colored(level, row, col)):
                    print('C\t', end='')
                else:
                    print('v\t', end='')
            print()

        print()
        print("v = video square, C = Color tinted video square")

        print()
        print("-------------- Level " + str(level) + " Color Summary ----------")
        if (is_colors_found(level)):
            print("Row\tCol\t(r,g,b)")
            print('---\t---\t-------')
        else:
            print("No color tints")

        for color in (color_requests):
            if (color['level'] == level):
                print(str(color['row']) + '\t' + str(color['col']) + '\t' + '(' +  str(color['r']) + "," + str(color['g']) + ',' + str(color['b']) + ')')

        print("-" * 48)
        print()

def is_number(input_string):
    try:
        int(input_string)
        return True
    except ValueError:
        return False

def handle_color(pyramid):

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
    while(not(re.fullmatch(r'\s*-?\d+\s*,\s*-?\d+\s*', cmd))):
        logger.error('ERROR: invalid row/col entered.')
        print('Enter row,col from (0,0) to (' + str(max_rows) + ',' + str(max_rows) + '): ',end='')
        cmd = input()
    
    row, col = map(int, cmd.split(','))
    while not (row >= 0 and row <= max_rows and col >= 0 and col <= max_rows):
        logger.error('ERROR: invalid row/col entered.')
        print('Enter row,col from (0,0) to (', max_rows,',',max_rows,'): ',end='')
        cmd = input()
        row, col = map(int, cmd.split(',')) 


    print('Enter a r,g,b color tint (0-255,0-255,0-255)' ,end='')
    cmd = input()

    while(not(re.fullmatch(r'\s*\d+\s*,\s*\d+\s*,\s*\d+\s*', cmd))):
        logger.error('ERROR: invalid numbers/format entered.')
        print('Enter a r,g,b color tint (0-255,0-255,0-255)' ,end='')
        cmd = input()

    r, g, b = map(int, cmd.split(','))
    while not (r >= 0 and r <= 255 and g >= 0 and g <= 255 and b >= 0 and b <= 255):
        logger.error('ERROR: invalid tint levels entered.')
        print('Enter a r,g,b color tint (0-255,0-255,0-255)' ,end='')
        cmd = input()
        r, g, b = map(int, cmd.split(','))

    color_requests.append({'level': level, 'row': row, 'col': col, 'r': r, 'g': g, 'b': b})
    #dump_color_requests()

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
