"""
---------------------------------------------------------------------------------------------------------

    out.py
    This module offers alternative functions (to print) to output text to the display.  These functions
    extend support for displaying color text.  There are also additional functions that make it easy to
    create text tables and display them.
    ©SEIKO EPSON CORPORATION 2021,2022. All rights reserved.

---------------------------------------------------------------------------------------------------------
"""

import os
import sys
import subprocess


# GLOBALS
ANSI_SUPPORT = not ( os.environ.get("TERM_PROGRAM")=="vscode" and os.environ.get("TERM")=="xterm-256color" ) # VS Code's integrated Git Bash only supports colors via print() not sys.stdout.write().

# BASIC ANSI MODS
MOD_NORMAL       = 0
MOD_BOLD         = 1
MOD_FAINT        = 2
MOD_ITALIC       = 3
MOD_UNDERLINE    = 4
MOD_BLINK        = 5
MOD_REVERSE      = 7
MOD_CROSSED      = 9
MOD_BLACK        = 30
MOD_RED          = 31
MOD_GREEN        = 32
MOD_YELLOW       = 33
MOD_BLUE         = 34
MOD_MAGENTA      = 35
MOD_CYAN         = 36
MOD_WHITE        = 37
MOD_BG           = 10
MOD_BRIGHT       = 60

# META MODS
MOD_ERROR    = MOD_BRIGHT+MOD_RED
MOD_WARNING  = MOD_BRIGHT+MOD_MAGENTA
MOD_FOCUS    = MOD_GREEN
MOD_CAPTION  = MOD_YELLOW
MOD_CMDLINE  = MOD_CYAN
MOD_INACTIVE = MOD_BRIGHT+MOD_BLACK

EQUALS = '\033[38;2;128;128;128m=\033[0m' if ANSI_SUPPORT else '='

outlogfile = ""

tablegrid = None
tablerows = 0
tablecols = 0
tablecellwidth = None
tablecellpad = 1
tablecelljustify = -1
tableheadings = None
tabledivider = False
tablemod = MOD_NORMAL
tablehelper = False

def output( value, mod=None, width=0, logonly=False ):
    """
    Formats and writes 'value' to the display with a newline (CR/LF).

    :param value: a string or int value
    :param mod: ANSI color or attribute mod
    :param width: field width (will pad spaces after to fit field width)
    :param logonly: writes text to log file only, and not to the display
    """
    t = value if (type(value) is str) else f'{value}'
    ft = fmt( t, mod, width )
    if not logonly:
        sys.stdout.write( ft+'\n' )
        sys.stdout.flush( )
    if outlogfile:
        f = open( outlogfile, "a" )
        # Use ft not t, because t is preformatted by kvp() etc.
        f.write( fmtstrip(ft)+'\n' )
        f.close( )


def out( value, mod=None, width=0, justify=-1, logonly=False ):
    """
    Formats and writes the value to the display *WITHOUT* a newline (CR/LF).

    :param value: a string or int value
    :param mod: ANSI color or attribute mod
    :param width: field width (will pad spaces after to fit field width)
    :param justify: -1=left, 0=center, 1=right
    :param logonly: writes text to log file only, and not to the display
    """
    t = value if (type(value) is str) else f'{value}'
    ft = fmt( t, mod, width, justify )
    if not logonly:
        sys.stdout.write( ft )
        sys.stdout.flush( )
    if outlogfile:
        f = open( outlogfile, "a" )
        f.write( fmtstrip(ft) )
        f.close( )


def outnext( num_lines=1, logonly=False ):
    """
    Goes to the next line (writes one or more CR/LFs).

    :param num_lines: the number of CR/LFs to write out.
    :param logonly: writes text to log file only, and not to the display
    """
    empty_lines = '\n' * num_lines
    if not logonly:
        sys.stdout.write( empty_lines )
        sys.stdout.flush( )
    if outlogfile:
        f = open( outlogfile, "a" )
        f.write( empty_lines )
        f.close( )


def output_divider( text=None, divchar='=', mod=None, lf=True, logonly=False ):
    """
    Shows a divider line with optional text centered inside, like the following:
    =============================== HEADING TEXT ===================================

    :param header: text to show inside the divider (optional)
    :param divchar: the character to use as the divider
    :param mod: ANSI color or attribute mod
    :param lf: True will do an extra linefeed after divider
    :param logonly: writes text to log file only, and not to the display
    """
    max_cols = 80
    if not text:
        output( divchar*max_cols, mod )
        if lf:
            outnext( )
    else:
        text_len = len( text )
        line_len = int( (max_cols-(len(text)+2))/2 )
        odd = 0 if (text_len%2)==0 else 1
        out( divchar*line_len, mod, logonly=logonly )
        out( f" {text} ", mod, logonly=logonly )
        out( divchar*(line_len+odd), mod, logonly=logonly )
        outnext( 2 if lf else 1 )


def outlog( logfile=None, append=False ):
    """
    Causes all out functions to write to a log file as well as the display.
    To stop logging to a file, call this function without a parameter.

    :param logfile: Name of the file to log to
                    If None, logging will stop.
    :param append: When True log output is appended to an existing file
                   When False, any existing file is deleted first.
    """
    global outlogfile
    outlogfile = logfile
    if not ( logfile is None or append ):
        open( outlogfile, "w" ).close( )


def fmt( value, mod=None, width=0, justify=-1 ):
    """
    'key=value'
    Formats and returns a string.

    :param value: a string or int value
    :param mod: ANSI color or attribute mod
    :param width: field width (will pad spaces after to fit field width)
    :param justify: -1=left, 0=center, 1=right
    """
    t = value if (type(value) is str) else f'{value}'
    if ANSI_SUPPORT and mod is not None:
        t = f'\033[{mod}m' + t + '\033[0m'
    if width <= 0:
        return t
    fieldwidth = len(t) - fmtlen(t) + width
    if justify == -1:
        return t.ljust( fieldwidth )
    elif justify == 1:
        return t.rjust( fieldwidth )
    return t.center( fieldwidth )


def fmtlen( text ):
    """
    Returns the true length of post-formatted text.
    The return count will exclude the ANSI escape sequence characters.
    """
    in_seq = False
    count = 0
    for c in text:
        if c == '\x1B':
            in_seq = True
        elif in_seq and c=='m':
            in_seq = False
        elif not in_seq:
            count = count + 1
    return count


def fmtstrip( text ):
    """
    Returns text without any ANSI formatting.
    """
    in_seq = False
    r = ''
    for c in text:
        if c == '\x1B':
            in_seq = True
        elif in_seq and c=='m':
            in_seq = False
        elif not in_seq:
            r += c
    return r


def kvp( key, value, mod=None, width=-1 ):
    """
    Formats and returns a string containing Key Value Pair (KVP).
    'key=value'

    :param key: key name
    :param value: a string or int value
    :param mod: ANSI color or attribute mod for the value field
    :param width: field width (will pad spaces after to fit field width)
    :returns:
    """
    t = fmt(key,MOD_FOCUS) + EQUALS + fmt(value,mod)
    if width == -1:
        return t + '  '
    return fmt( t, None, width )


def outputkvp( key, value, mod=None, width=-1 ):
    output( kvp(key,value,mod,width) )


def outkvp( key, value, mod=None, width=-1 ):
    out( kvp(key,value,mod,width) )


def cellkvp( x, y, key, value, mod=None, width=0 ):
    cell( x, y, kvp(key,value,mod,width) )


def khp( key, value, mod=None, precision=4, width=-1 ):
    """
    Formats and returns a string containing Key Hex Pair (KHP).
    'key=3C02'

    :param key: key name
    :param value: int value (which will be formatted as hex)
    :param mod: ANSI color or attribute mod for the value field
    :param precision:
    :param width: field width (will pad spaces after to fit field width)
    """
    t = fmt(key,FOCUS) + EQUALS + fmt(f'{value:0{precision}X}',mod)
    if width == -1:
        return t + '  '
    return fmt( t, None, width )


def outputkhp( key, value, mod=None, precision=4, width=-1 ):
    output( khp(key,value,mod,precision,width) )


def outkhp( key, value, mod=None, precision=4, width=-1 ):
    out( khp(key,value,mod,precision,width) )


def cellkhp( x, y, key, value, mod=None, precision=4, width=0 ):
    cell( x, y, khp(key,value,mod,precision,width) )


def reg( index, value, mask=None, desc="", mod=None, width=-1 ):
    """
    Formats and returns a string containing Key Value Pair (KVP) which shows a register assignment.
    'REG[0002]=3C02'

    :param index: register index
    :param value: register value
    :param mask: an optional bitfield mask
    :param desc: an optional description of the assignment
    :param mod: ANSI color or attribute mod for the value field
    :param width: field width (will pad spaces after to fit field width)
    """
    precision = 4 if (mask is None or mask==0xFFFFFFFF) else 1
    t = fmt( f'REG[{index:04X}' + ('' if (mask is None or mask==0xFFFFFFFF) else
             f':{mask:04X}')+']') + EQUALS + fmt(f'{value:0{precision}X}',mod) + ((' '+desc) if desc else desc)
    if width == -1:
        return t + '  '
    return fmt( t, None, width )


def outputreg( index, value, mask=None, desc="", mod=None, width=-1 ):
    output( reg(index,value,mask,desc,mod,width) )


def outreg( index, value, mask=None, desc="", mod=None, width=-1 ):
    out( reg(index,value,mask,desc,mod,width) )


def cellreg( x, y, index, value, mask=None, desc="", mod=None, width=0 ):
    cell( x, y, reg(index,value,mask,desc,mod,width) )


def table( cols, rows, cell_width=None, pad=1, justify=-1, headings=None, divider=0, mod=MOD_NORMAL, helper=False ):
    """
    Creates a virtual display table to write text into.
    Use cell() functions to write to the table.
    Use outputtable() to output the table to the display.
    IMPORTANT: Only one virtual table can be created at a time.

    :param rows: initial number of rows (can grow if the x,y params to cell() exceed size)
    :param cols: initial number of cols (can grow if the x,y params to cell() exceed size)
    :param cell_width: if specified, enforces all table cells to be this many characters wide
    :param pad: number of spaces between each column
    :param justify: cell alignment where -1=left, 0=center, 1=right
    :param headings: list of strings that represent the column labels
                    (make sure the number of strings match the cols parameter)
    :param divider: 1=dashed line under the header, 2=dashed line under table, 3=both
    :param mod: ANSI color or attribute mod for the heading and divider lines
    :param helper: (useful during creating tables for the first time) if True, labels all the empty cells with (x,y)
    """
    global tablegrid
    global tablerows
    global tablecols
    global tablecellwidth
    global tablecellpad
    global tablecelljustify
    global tableheadings
    global tabledivider
    global tablemod
    global tablehelper

    # tablegrid = [[0 for yy in range(rows)] for xx in range(cols)]
    tablegrid = [[0 for _ in range(rows)] for _ in range(cols)]
    tablerows, tablecols = rows, cols
    tablecellwidth = cell_width
    tablecellpad = pad
    tablecelljustify = justify
    tableheadings = headings
    tabledivider = divider
    tablemod = mod
    tablehelper = helper

    for y in range(rows):
        for x in range(cols):
            tablegrid[x][y] = fmt( f'({x},{y})' if helper else ' ', MOD_FAINT )


def cell( x, y, value, mod=None ):
    """
    Writes to a cell in the virtual table.
    The table will grow in size to fit (x,y).
    :param x: Table column to write to
    :type x: Integer
    :param y:
    :type y:
    :param value:
    :type value:
    :param mod:
    :type mod:
    :return:
    :rtype:
    """
    global tablegrid

    if x>=tablecols or y>=tablerows:
        resize_table_to_fit( x, y )
    tablegrid[x][y] = fmt( value, mod )


def celldivider( y ):
    """
    Writes a divider line at the given row in the virtual table.
    """
    global tablegrid

    for x in range(tablecols):
        tablegrid[x][y] = '--'


def outputtable( ):
    """
    Takes the current virtual table and displays it. After displaying the table, global variables are cleared so the
    next instance of the table can begin.
    """
    global tablegrid
    global tablecellwidth

    if tablegrid is not None:
        # determine column widths
        if tablecellwidth is None:
            widths = [0] * tablecols
            for x in range(tablecols):
                if tableheadings is not None:
                    widths[x] = 0 if x >= len(tableheadings) else fmtlen(tableheadings[x])
                for y in range(tablerows):
                    w = fmtlen( tablegrid[x][y] )
                    if w > widths[x]:
                        widths[x] = w
        else:
            widths = [tablecellwidth] * tablecols
        # write out header
        if tableheadings is not None:
            for x in range(tablecols):
                out('' if x >= len(tableheadings) else tableheadings[x], tablemod, widths[x], 0)
                if tablecellpad:
                    out( ' '*tablecellpad, width=tablecellpad )
            outnext( )
        # write out header divider
        if tabledivider & 1:
            for x in range(tablecols):
                out( ('-'*widths[x]), tablemod, widths[x] )
                if tablecellpad:
                    out( ' '*tablecellpad, width=tablecellpad )
            outnext()
        # write out each cell
        for y in range(tablerows):
            for x in range(tablecols):
                if tablegrid[x][y] == '--':
                    out( ('-'*widths[x]), tablemod, widths[x] )
                else:
                    out( tablegrid[x][y], width=widths[x], justify=tablecelljustify )
                if tablecellpad:
                    out( ' '*tablecellpad, width=tablecellpad )
            outnext( )
        # write out footer divider
        if tabledivider & 2:
            for x in range(tablecols):
                out( '-'*widths[x], tablemod, widths[x] )
                if tablecellpad:
                    out( ' '*tablecellpad, width=tablecellpad )
            outnext()

        # free table
        tablegrid = None
        tablecellwidth = None

# --------------------------------------------------------------------------------------------------

# PRIVATE STUFF


def resize_table_to_fit( x, y ):
    global tablegrid
    global tablerows
    global tablecols
    # global tablehelper
    rows = max( tablerows, y+1 )
    cols = max( tablecols, x+1 )
    # new = [[0 for yy in range(rows)] for xx in range(cols)]
    new = [[0 for _ in range(rows)] for _ in range(cols)]
    for yy in range(rows):
        for xx in range(cols):
            if xx < tablecols and yy < tablerows:
                new[xx][yy] = tablegrid[xx][yy]
            else:
                new[xx][yy] = fmt( f'({xx},{yy})' if tablehelper else ' ', MOD_FAINT )
    tablegrid = new
    tablerows = rows
    tablecols = cols



