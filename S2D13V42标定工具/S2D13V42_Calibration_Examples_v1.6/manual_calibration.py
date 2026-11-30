'''
manual_calibration.py
(C)SEIKO EPSON CORPORATION 2023,2025. All rights reserved.
'''




import os
import shutil
import keyboard                 # pip install keyboard
import numpy as np              # pip install numpy
from   hardware import *
from   settings import Settings
from   core_functions import *




title                 = 'EPSON S2D13V42 MANUAL CALIBRATION EXAMPLE'
hw                    = Hardware( )
settings              = Settings( True )
baseline_init_file    = "baseline_init_sequence.csv"
baseline_coeff_file   = "baseline_coefficients.csv"
result_coeff_file     = f"{results_path}coefficients.csv"
result_reg_file       = f"{results_path}coefficients_reg_values.csv"

baseline_A,baseline_B = None,None                                       # Input baseline coefficients
baseline_out_delay    = None                                            # Input baseline Output Line Delay
baseline_min_delay    = None                                            # Input baseline Min Output Line Delay
baseline_max_delay    = None                                            # Input baseline Max Output Line Delay

result_A,result_B     = None,None                                       # Output result coefficients
result_out_delay      = None                                            # Output baseline Output Line Delay

current_transform     = 0                                               # The transform that the user is currently adjusting
apply_transforms      = True                                            # Allows user to toggle all transforms ON or OFF

ANSI_SUPPORT          = not ( os.environ.get("TERM_PROGRAM")=="vscode" and os.environ.get("TERM")=="xterm-256color" ) # VS Code's integrated Git Bash only supports colors via print() not sys.stdout.write().
NONE                  = -1
BLACK                 = 0
DARKRED               = 1
DARKGREEN             = 2
DARKYELLOW            = 3
DARKBLUE              = 4
DARKMAGENTA           = 5
DARKCYAN              = 6
GRAY                  = 7
DARKGRAY              = 60
RED                   = 61
GREEN                 = 62
YELLOW                = 63
BLUE                  = 64
MAGENTA               = 65
CYAN                  = 66
WHITE                 = 67
HIGHLIGHT             = BLUE
NORM                  = f'\033[{30+WHITE};{40+DARKBLUE}m'
INV                   = f'\033[{30+BLACK};{40+WHITE}m'

if shutil.which('stty'):
    # Git Bash shell
    max_size          = os.popen('stty size','r').read().split( )
    max_rows          = int( max_size[0] )
    max_cols          = int( max_size[1] )
else:
    # Windows Command Prompt
    max_size          = shutil.get_terminal_size( )
    max_rows          = max_size.lines
    max_cols          = max_size.columns
    os.system('')     # This makes ANSI work in cmd.exe




def main( ):
    global baseline_A
    global baseline_B
    global baseline_out_delay
    global baseline_min_delay
    global baseline_max_delay

    create_results_directory( )

    # First make sure everything is okay.
    if not ANSI_SUPPORT:
        error( "\nERROR: Please run this in a console with ANSI support! (like Git Bash or Command Prompt)" )
    last_transform = Transform( len(Transform)-1 )
    if os.path.isfile(f"{results_path}{last_transform.name}_min_coefficients.csv") is False:
        error( f"ERROR: Could not find '{results_path}{last_transform.name}_min_coefficients.csv'.\n       Please follow the Manual Calibration Steps in S2D13V42_Calibration_Examples.pdf!" )
    hw.read( REG5002_COEFF_BUF_STATUS )
    if not hw.is_connected():
        error( "\nERROR: Could not connect to S2D13V42!" )

    # Read input coefficients from file
    baseline_A,baseline_B,baseline_min_delay,baseline_out_delay,baseline_max_delay = load_coefficients_csv( baseline_coeff_file, True )

    # Initialize hardware
    print( f" Initializing S2D13V42" )
    send_transforms( True )

    # Show text-based UI
    print( f" Loading console UI\n" )
    init_console( )
    show_active_transforms( )
    update_console( )

    # Prompt user and apply transforms
    while prompt_user():
        continue

    # Exit text-based UI
    remove_console( )

    # Save files
    settings.save( True )
    if len(settings.transform_order) > 0:
        print( f" Saving {result_coeff_file}" )
        print( f" Saving {result_reg_file}" )
        hsync_delay,vsync_delay = calculate_sync_delays( settings, result_out_delay )
        save_coefficients_csv( result_A, result_B, result_coeff_file, result_reg_file, baseline_min_delay, result_out_delay, baseline_max_delay, hsync_delay, vsync_delay )




def send_transforms( force_hardware_reset:bool=False ):
    #
    #  Iterates over the active list of transforms to generate new coefficients and then send it to hardware.
    #
    global result_A
    global result_B
    global result_out_delay

    num_coeffs = len( baseline_A )
    if result_A == None:
        result_A = [None] * num_coeffs
        result_B = [None] * num_coeffs
    for i in range(num_coeffs):
        result_A[i] = baseline_A[i]
        result_B[i] = baseline_B[i]
    result_out_delay = baseline_out_delay

    #
    #  Apply each transform
    #

    if apply_transforms:
        for i,t in enumerate(settings.transform_order):
            if not settings.transform_value[i] == 0:
                (result_A,result_B,result_out_delay) = linear_interpolate( t, settings.transform_value[i], result_A, result_B, result_out_delay )

    #
    #  Determine if we can just update the coefficients, or need to perform a soft reset and full
    #  initialization of S2D13V42.  If the new calculated Output Line Delay exceeds the range of
    #  baseline's Min and Max Output Line Delays, then the S2D13V42 will no longer show a proper
    #  image.
    #

    if force_hardware_reset:
        soft_reset = True
    elif result_out_delay<baseline_min_delay and result_out_delay>baseline_max_delay:
        soft_reset = True
    else:
        soft_reset = False

    if soft_reset:
        #
        #  Do a soft reset on S2D13V42 and then initialize it with new results.
        #

        # First generate register values for the new coefficients and delays.
        hsync_delay,vsync_delay = calculate_sync_delays( settings, result_out_delay )
        coeff_sequence = create_coefficient_register_values( settings.coeff.buffer, result_A, result_B, result_out_delay, hsync_delay, vsync_delay )

        # Do a soft reset on hardware.
        hw.soft_reset( )

        # Re-initialize the hardware with baseline initialization register sequence (suppress trigger registers in sequence).
        hw.load_csv( baseline_init_file, True )

        # Send new register values to hardware.
        for i in range(len(coeff_sequence)):
            hw.write( coeff_sequence[i][0], coeff_sequence[i][1] )

        # Trigger hardware to use new register values.
        hw.trigger( )

    else:
        #
        #  Just update the coefficients and use double-buffer to make it seamless.
        #

        # What coefficient buffer are we currently using?
        buffer = hw.read( REG5002_COEFF_BUF_STATUS )
        buffer = 1 - buffer

        # Generate register values only for coefficients (not delays).
        coeff_sequence = create_coefficient_register_values( buffer, result_A, result_B )

        # Send new register values to hardware (trigger is not necessary for coefficient registers).
        for i in range(len(coeff_sequence)):
            hw.write( coeff_sequence[i][0], coeff_sequence[i][1] )

        # Activate other buffer
        if buffer == 0:
            hw.write( REG5000_COEFF_BUF_SELECT, 0xD9A5 )
        else:
            hw.write( REG5000_COEFF_BUF_SELECT, 0x6E5B )




def reset_transforms( ):
    #
    #  Removes all transforms from the active list of transforms.
    #
    settings.transform_order = []
    settings.transform_value = []
    current_transform = 0
    send_transforms( )
    print( f" All software transforms are reset to 0.\n" )




def prompt_user( ) -> bool:
    #
    #  Prompts the user for a command.
    #
    global settings
    global current_transform
    global apply_transforms

    # Get user command
    key = get_key( )
    status( )

    # Process command
    if not key == "":

        if key == 'up': # Select previous item
            if current_transform > 0:
                current_transform -= 1
            show_active_transforms( )

        elif key == 'down': # Select next item
            if current_transform < len(settings.transform_order)-1:
                current_transform += 1
            show_active_transforms( )

        elif key == 'a': # Add
            add_transform( )
            show_active_transforms( )

        elif key=='+' or key=='=': # Increase
            if len(settings.transform_order) > 0:
                settings.transform_value[current_transform] = settings.transform_value[current_transform] + step_percent[current_transform]
                show_active_transforms( )
                send_transforms( )
                verify_coefficients( )

        elif key == '-': # Decrease
            if len(settings.transform_order) > 0:
                settings.transform_value[current_transform] = settings.transform_value[current_transform] - step_percent[current_transform]
                show_active_transforms( )
                send_transforms( )
                verify_coefficients( )

        elif key=='e' or key=='enter': # Enter
            if len(settings.transform_order) > 0:
                x = transform_list_x
                y = transform_list_y + current_transform + 1
                out( f" ", x, y, NONE, HIGHLIGHT, False ) # remove pre arrow
                x += 1+18
                out( f"{settings.transform_value[current_transform]:.3f}", x+1, y, BLUE )
                out( ">", x, y, NONE, HIGHLIGHT, False )
                move( x+1, y )
                value = input( ).strip( ).lower( )
                if is_float(value):
                    settings.transform_value[current_transform] = float(value)
                    send_transforms( )
                show_active_transforms( )
                verify_coefficients( )

        elif key == 'z': # Zero
            if len(settings.transform_order) > 0:
                settings.transform_value[current_transform] = 0
                send_transforms( )
                show_active_transforms( )

        elif key=='r' or key=='delete': # Remove
            if len(settings.transform_order) > 0:
                del( settings.transform_order[current_transform] )
                del( settings.transform_value[current_transform] )
                if current_transform>0 and current_transform==len(settings.transform_order):
                    current_transform -= 1
                send_transforms( )
                show_active_transforms( )

        elif key == 'u': # Move Up
            if current_transform > 0:
                t = settings.transform_order[current_transform]
                v = settings.transform_value[current_transform]
                settings.transform_order[current_transform] = settings.transform_order[current_transform-1]
                settings.transform_value[current_transform] = settings.transform_value[current_transform-1]
                settings.transform_order[current_transform-1] = t
                settings.transform_value[current_transform-1] = v
                current_transform -= 1
                send_transforms( )
                show_active_transforms( )

        elif key == 'd': # Move Down
            if len(settings.transform_order)>0 and current_transform<len(settings.transform_order)-1:
                t = settings.transform_order[current_transform]
                v = settings.transform_value[current_transform]
                settings.transform_order[current_transform] = settings.transform_order[current_transform+1]
                settings.transform_value[current_transform] = settings.transform_value[current_transform+1]
                settings.transform_order[current_transform+1] = t
                settings.transform_value[current_transform+1] = v
                current_transform += 1
                send_transforms( )
                show_active_transforms( )

        elif key == 't': # Toggle
            if len(settings.transform_order) > 0:
                apply_transforms = not apply_transforms
                send_transforms( )
                show_active_transforms( )

        elif key == 'l': # Output Line Delays
            if len(settings.transform_order) > 0:
                show_all_output_line_delays( )
                show_active_transforms( )

        elif key == 'esc': # Esc
            # Do nothing
            return True

        elif key == 'q': # Quit
            return False

        else:
            status( f"*** {key} is an unknown command ***" )
            
    return True



def verify_coefficients( ):
    
    global result_A
    global result_B
    
        
    #Error flag
    is_error = False
    
    #these are the minimum and maximum ranges for each coefficient
    a_min = np.array( [-65536, -131072, -65536, -262144, -524288, -131072, -2097152, -1048576, -4194304, -524288, -8388608, -4194304, -2097152, -16777216, -1048576] )
    a_max = np.array( [65535, 131071, 65535, 262143, 524287, 131071, 2097151, 1048575, 4194303, 524287, 8388607, 4194303, 2097151, 16777215, 1048575] )
    b_min = np.array( [-65536, -65536, -65536, -131072, -262144, -65536, -1048576, -524288, -2097152, -262144, -4194304, -2097152, -1048576, -8388608, -524288] )
    b_max = np.array( [65535, 65535, 65535, 131071, 262143, 65535, 1048575, 524287, 2097151, 262143, 4194303, 2097151, 1048575, 8388607, 524287] )


    for i in range(15):
        #based on the index, test each coefficient to make sure it is within range
        #test A coefficients 
        if result_A[i]<a_min[i] or result_A[i]>a_max[i]:
            is_error = True

        
        #test B coefficients 
        if result_B[i]<b_min[i] or result_B[i]>b_max[i]:
            is_error = True

    #if any coefficient is out of range, print a warning
    if is_error == True:
        out( f" Coefficient Out of Range!!!  ", (max_cols-transform_list_w)/2 + 1, ((max_rows-len(Transform))/2) -4, RED, DARKBLUE )
    else:
        out( f" Coefficients Verified: OK  ", (max_cols-transform_list_w)/2 + 1, ((max_rows-len(Transform))/2) -4, GRAY, DARKBLUE )




def show_active_transforms( ):
    #
    #  Shows the active list of transforms on the console.
    #
    global transform_list_w
    global transform_list_y
    global transform_list_x
    transform_list_w = 30  # 1+18+10+1
    transform_list_y = (max_rows-len(Transform))/2
    transform_list_x = (max_cols-transform_list_w)/2 + 1

    clear_mid_console( )
    out( f" {'TRANSFORM':18}{'PERCENT':>10} ", transform_list_x, transform_list_y, DARKBLUE, WHITE )
    if len(settings.transform_order) == 0:
        out( f" {'-No Transforms Selected-':^28} ", transform_list_x, transform_list_y+1, GRAY )
    else:
        for i,t in enumerate(settings.transform_order):
            if i == current_transform:
                pre = ">"
                bg = HIGHLIGHT
            else:
                pre = " "
                bg = NONE
            if apply_transforms:
                fg = NONE
                val = f"{settings.transform_value[i]:8.3f}%"
            else:
                fg = GRAY
                val = "OFF"
            out( f"{pre}{transform_name[t.value]:18}{val:>10} ", transform_list_x, transform_list_y+i+1, fg, bg )

    # Menu:  Add  +Increase  -Decrease  EnterEdit  Zero  Remove  MoveUp  MoveDown  Toggle  LineDelays  Save  Quit
    if len(settings.transform_order) > 0:
        out( f'{INV}A{NORM}dd  {INV}+{NORM}Increase  {INV}-{NORM}Decrease  {INV}Enter{NORM}Edit  {INV}Z{NORM}ero  {INV}R{NORM}emove  Move{INV}U{NORM}p  Move{INV}D{NORM}own  {INV}T{NORM}oggle  {INV}L{NORM}ineDelays  {INV}Q{NORM}uit&Save', (max_cols-100)/2+1, max_rows-1 )
    else:
        out( f'{INV}A{NORM}dd  {INV}Q{NORM}uit', (max_cols-100)/2+1, max_rows-1 )




def add_transform( ):
    #
    #  Allow user to add a new transform to the active list.
    #
    global current_transform

    i = 0
    while True:
        show_all_transforms( i )
        k = get_key( )
        if k == 'enter':
            settings.transform_order.append( Transform(i) )
            settings.transform_value.append( 0.0 )
            current_transform = len(settings.transform_order) - 1
            break
        elif k == 'esc':
            break
        elif k == 'up': # Select previous item
            if i > 0:
                i -= 1
        elif k == 'down': # Select next item
            if i < len(Transform)-1:
                i += 1





def show_all_transforms( selected_transform=0 ):
    #
    #  Show a list of all transforms on the console so that the user can choose one.
    #
    clear_mid_console( )
    out( f" {'SELECT NEW TRANSFORM':^28} ", transform_list_x, transform_list_y, DARKBLUE, WHITE )
    for i,t in enumerate(Transform):
        if i == selected_transform:
            pre = ">"
            bg = HIGHLIGHT
        else:
            pre = " "
            bg = NONE
        fg = NONE
        out( f"{pre}{transform_name[i]:28} ", transform_list_x, transform_list_y+i+1, fg, bg )

    # Menu:  EnterAdd  EscCancel
    out( f'{INV}Enter{NORM}Add  {INV}Esc{NORM}Cancel', (max_cols-100)/2+1, max_rows-1 )




def show_all_output_line_delays( ):
    #
    #  Shows the current delay and all the delays for each max and min transform.
    #
    list_w = 48  # 18+2+13+2+13
    list_y = (max_rows-len(Transform)-5)/2
    list_x = (max_cols-list_w)/2 + 1

    clear_mid_console( )

    # current
    if result_out_delay == None:
        out( "{'current':>18}  None (transforms haven't been applied yet)", list_x, list_y )
    else:
        out( f"{'current':>18}  [{result_out_delay}]", list_x, list_y )
    list_y += 1

    # baseline
    delay_text = get_file_delays( baseline_coeff_file )
    out( f"{'baseline':>18}  {delay_text:<14}", list_x, list_y )
    list_y += 1

    # nowarp
    delay_text = get_file_delays( f"{results_path}nowarp_coefficients.csv" )
    out( f"{'nowarp':>18}  {delay_text:<14}", list_x, list_y )
    list_y += 2

    # all transforms
    out( f"{'':>18}     {'MAX':<14}MIN", list_x, list_y )
    list_y += 1
    for t in Transform:
        max_text = get_file_delays( f"{results_path}{t.name}_max_coefficients.csv" )
        min_text = get_file_delays( f"{results_path}{t.name}_min_coefficients.csv" )
        out( f"{transform_name[t.value]:>18}  {max_text:<14}{min_text}", list_x, list_y )
        list_y += 1

    out( 'Press any key to return to main screen', (max_cols-100)/2+1, max_rows-1 )

    get_key( )




def get_file_delays( filename:str ) -> str:
    #
    #  Extracts the output line delays from coefficients file.
    #
    _,_,min_delay,out_delay,max_delay = load_coefficients_csv( filename )
    return f"{min_delay}-[{out_delay}]-{max_delay}"




def init_console( ):
    #
    #  Display a text-based UI on the console (paint the console blue).
    #
    sys.stdout.write( f'\033[{30+DARKBLUE};{40+WHITE}m' )
    sys.stdout.write( f'\033[K\n' )
    sys.stdout.write( f'{title.center(max_cols)}\033[K\n' )
    sys.stdout.write( f'\033[K\n' )
    sys.stdout.write( NORM )
    for _ in range(max_rows-4):
        sys.stdout.write( f'\033[K\n' )
    sys.stdout.write( f'\033[K' )




def clear_mid_console( ):
    #
    #  Clears the mid-region of the console window, and leaves the title bar and bottom menu.
    #
    move( 1, 4 )
    for _ in range(max_rows-8):
        sys.stdout.write( f'\033[K\n' )
    sys.stdout.write( f'\033[K' )
    sys.stdout.write( NORM )




def update_console( ):
    #
    #  Causes the console to update pending changes.
    #
    sys.stdout.flush( )




def remove_console( ):
    #
    #  Removes the custom blue console look.
    #
    move( 1, 1 )
    sys.stdout.write( f'\033[0m' )
    for _ in range(max_rows-1):
        sys.stdout.write( f'\033[K\n' )
    sys.stdout.write( f'\033[K' )
    move( 1, 1 )
    update_console( )




def move( x, y ):
    #
    #  Moves the text cursor on the console.
    #
    sys.stdout.write( f'\033[{int(y)};{int(x)}H' )




def out( text, x, y, fg=NONE, bg=NONE, clear_eol=True ):
    #
    #  Writes text to the console at a (x,y) position.
    #
    move( x, y )
    if not fg == NONE:
        sys.stdout.write( f'\033[{30+fg}m' )
    if not bg == NONE:
        sys.stdout.write( f'\033[{40+bg}m' )
    sys.stdout.write( text )
    sys.stdout.write( NORM )
    if clear_eol:
        sys.stdout.write( f'\033[K' )
    sys.stdout.flush( )




def status( text="" ):
    #
    #  Writes status text to the console.
    #
    move( 0, max_rows-3 )
    sys.stdout.write( f'\033[K' )
    if not text == "":
        out( text, (max_cols-len(text))/2+1, max_rows-3 )




def error( text ):
    #
    #  Writes an error message to the console and exits the script.
    #
    remove_console( )
    sys.stdout.write( f'\033[{30+RED};{40+BLACK}m' )
    sys.stdout.write( text )
    sys.stdout.write( '\n' )
    sys.stdout.write( f'\033[0m' )
    update_console( )
    exit( )




def get_key( ):
    #
    #  Gets user keystroke.
    #
    move( 1, 1 )  # Hide cursor by moving it out of way
    while True:
        e = keyboard.read_event( suppress=True )
        if e.event_type == "up":
            continue
        else:
            break
    return e.name




if __name__ == "__main__":
    main( )



