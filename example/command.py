#
# STUDENTS NEED TO ADD CODE HERE
# Students need to add code in this module and change any functions as needed.
#

# STUDENTS WILL PROBAbLY NEED TO IMPORT THESE TWO MODULES
# import config
# import video


from config import logger
import re
import video
import config

import my_video_player
from my_video_player import VideoPlayer
from PyQt5 import QtWidgets
import sys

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


def get_file_name(level, row, col):
    if(level == 0):
        return config.PROJECT_DIR + \
        '/video/pyramid/level_000/x_000_y_000_width_640_height_360.mp4'
    else:
        div = 2 ** level
        x = (640//div) * row
        y = (360//div) * col

        if (x < 100):
            xstr = '0' + str(x)
        else:
            xstr = str(x)

        if (y < 100):
            ystr = '0' + str(y)
        else:
            ystr = str(y)

        if (x == 0):
            xstr = '000'
        if (y == 0):
            ystr = '000'

        width = (640//div) * 1
        height = (360//div) * 1
        
        if (width < 100):
            width_str = '0' + str(width)
        else:
            width_str = str(width)

        if (height < 100):
            height_str = '0' + str(height)
        else:
            height_str = str(height)

        filename = config.PROJECT_DIR + '/video/pyramid/level_00' + str(level) + '/x_'+xstr + '_y_' + ystr + '_width_'+ width_str + '_height_' + height_str + '.mp4'
        #print(filename)
        return filename


def handle_execute(pyramid):
    print()
    print('executing the pyramid')

    tints0 = []
    tints1 = []
    tints2 = []
    tints3 = []

    # generate tints
    for creq in color_requests:
        level = creq['level']
        row = creq['row']
        col = creq['col']

        name = "level" + str(level) + str(row) + str(col)
        file = get_file_name(level,row,col)
        #print("lasya filename: " + file)

        #FIXME: how to get x, y?
        div = 2 ** level
        x = (640/div) * row
        y = (360/div) * col

        tint = video.color_tint(name, file, creq['r'], creq['g'], creq['b'])
        
        if level == 0:
            tints0.append({'tint':tint, 'x': x, 'y':y})
        elif level == 1:
            tints1.append({'tint':tint, 'x': x, 'y':y})
        elif level == 2:
            tints2.append({'tint':tint, 'x': x, 'y':y})
        elif level == 3:
            tints3.append({'tint':tint, 'x': x, 'y':y})

    #layover
    if len(tints0) != 0:
        tnt = tints0[0];
        file = tnt['tint']
    else:
        file = config.PROJECT_DIR + '/video/pyramid/level_000/x_000_y_000_width_640_height_360.mp4'



    for tint in (tints1):
        name= 'l1over'
        file = video.over(name, tint['tint'], file, tint['x'], tint['y'])

    for tint in (tints2):
        name= 'l2over'
        #file = video.over(name, tint, file, x, y)
        file = video.over(name, tint['tint'], file, tint['x'], tint['y'])


    for tint in (tints3):
        name= 'l3over'
        #file = video.over(name, tint, file, x, y)
        file = video.over(name, tint['tint'], file, tint['x'], tint['y'])

    name = 'result'
    result_video_with_audio = video.audio(name, file,
                                          config.SOURCE_AUDIO_FILE_PATH)
    
    app = QtWidgets.QApplication(sys.argv)
    player = VideoPlayer(result_video_with_audio)
    player.show()
    player.play()  # 🔥 starts playing automatically
    sys.exit(app.exec_())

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
