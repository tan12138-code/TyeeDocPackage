'''
Manual Calibration Setup
(C)SEIKO EPSON CORPORATION 2023,2025. All rights reserved.
'''




import argparse
import sys
import os
import numpy as np              # pip install numpy
from   settings import Settings
from   core_functions import *




settings = Settings( )
debug = False                        # show debugging information
nowarp = [ ]                         # represents an identity forward map that represents the screen with no warping
toprow = 0
midrow = settings.dot.rows // 2
botrow = settings.dot.rows - 1
leftcol = 0
rightcol = settings.dot.cols - 1





def main( ):
    global nowarp

    create_results_directory( )
    process_commandline( )

    print( "\r\nCreating transform files... please be patient.\r\n", flush=True )

    print( f"{'NAME':<7}" + f"{'FILES':<46}" + "DELAYS" )
    print( "------ --------------------------------------------- -----------------------------------------------" )

    # Nowarp files
    print( f"1. {'No Warp (Identity)'}", flush=True )
    nowarp = create_calibration_dot_coordinates( settings, "input", True )
    create_files( "nowarp", "", nowarp, nowarp )

    # Linear files
    for transform in Transform:
        print( f"\n{transform.value+2}. {transform_name[transform.value]:}", flush=True )
        maxcoords,mincoords = create_max_min_forward_maps( transform )
        create_files( transform.name, "max", nowarp, maxcoords )
        create_files( transform.name, "min", nowarp, mincoords )

    print( "------ --------------------------------------------- -----------------------------------------------" )




def process_commandline( ):
    global debug

    # Parse args
    parser = argparse.ArgumentParser( description="Creates polynomial coefficients for each transform used in further scripts.", formatter_class=lambda prog:argparse.RawTextHelpFormatter(prog,width=120) )  # formatter_class is a trick used to prevent wrap at 80 cols
    parser.add_argument( "-d","--debug", action="store_true", help="Debug mode" )
    args = parser.parse_args( )

    # Validate args
    debug = args.debug




def create_max_min_forward_maps( transform:Transform ) -> tuple:
    maxcoords = [None] * settings.dot.rows*settings.dot.cols
    mincoords = [None] * settings.dot.rows*settings.dot.cols

    if transform == Transform.vtrap:

        #   |\_____                   _____/|
        #   |      \_____       _____/      |
        #   |            \     /            |
        #   |             |   |             |
        #   |             |   |             |
        #   |       _____/     \_____       |
        #   | _____/                 \_____ |
        #   |/                             \|
        #         Min               Max      

        # Min
        tilt_row( mincoords, toprow, settings.input.height*max_percent_movement[transform.value]/100, False )
        tilt_row( mincoords, botrow, settings.input.height*max_percent_movement[transform.value]/100, True )
        interpolate_midrows( mincoords )

        # Max
        tilt_row( maxcoords, toprow, settings.input.height*max_percent_movement[transform.value]/100, True )
        tilt_row( maxcoords, botrow, settings.input.height*max_percent_movement[transform.value]/100, False )
        interpolate_midrows( maxcoords )

    elif transform == Transform.htrap:

        #       _______      _________________
        #      /       \     \               /
        #     /         \     \             / 
        #    /           \     \           /  
        #   /             \     \         /   
        #  /_______________\     \_______/    
        #         Min               Max       

        # Min
        tilt_col( mincoords, leftcol,  settings.input.width*max_percent_movement[transform.value]/100, True )
        tilt_col( mincoords, rightcol, settings.input.width*max_percent_movement[transform.value]/100, False )
        interpolate_midcols( mincoords )

        # Max
        tilt_col( maxcoords, leftcol,  settings.input.width*max_percent_movement[transform.value]/100, False )
        tilt_col( maxcoords, rightcol, settings.input.width*max_percent_movement[transform.value]/100, True )
        interpolate_midcols( maxcoords )

    elif transform == Transform.vcushion:

        #                       ___________  
        #                      /           \ 
        #   |\___________/|   |             |
        #   |             |   |             |
        #   |             |   |             |
        #   | ___________ |   |             |
        #   |/           \|   |             |
        #                      \___________/ 
        #         Min               Max      

        # Min
        apply_horz_arc( mincoords, toprow, settings.input.height*max_percent_movement[transform.value]/100, True )
        apply_horz_arc( mincoords, botrow, settings.input.height*max_percent_movement[transform.value]/100, False )
        interpolate_midrows( mincoords )

        # Max
        apply_horz_arc( maxcoords, toprow, settings.input.height*max_percent_movement[transform.value]/100, False )
        apply_horz_arc( maxcoords, botrow, settings.input.height*max_percent_movement[transform.value]/100, True )
        interpolate_midrows( maxcoords )

    elif transform == Transform.hcushion:

        #   _____________    _____________  
        #   \           /   /             \ 
        #    |         |   |               |
        #    |         |   |               |
        #    |         |   |               |
        #   /___________\   \_____________/ 
        #        Min              Max       

        # Min
        apply_vert_arc( mincoords, leftcol,  settings.input.width*max_percent_movement[transform.value]/100, False )
        apply_vert_arc( mincoords, rightcol, settings.input.width*max_percent_movement[transform.value]/100, True )
        interpolate_midcols( mincoords )

        # Max
        apply_vert_arc( maxcoords, leftcol,  settings.input.width*max_percent_movement[transform.value]/100, True )
        apply_vert_arc( maxcoords, rightcol, settings.input.width*max_percent_movement[transform.value]/100, False )
        interpolate_midcols( maxcoords )

    elif transform == Transform.vsmile:

        #     ___________                    
        #    /           \                   
        #   |             |   |\___________/|
        #   |             |   |             |
        #   |             |   |             |
        #   | ___________ |   |             |
        #   |/           \|   |             |
        #                      \___________/ 
        #         Min               Max      

        # Min
        apply_horz_arc( mincoords, toprow, settings.input.height*max_percent_movement[transform.value]/100, False )
        apply_horz_arc( mincoords, botrow, settings.input.height*max_percent_movement[transform.value]/100, False )
        interpolate_midrows( mincoords )

        # Max
        apply_horz_arc( maxcoords, toprow, settings.input.height*max_percent_movement[transform.value]/100, True )
        apply_horz_arc( maxcoords, botrow, settings.input.height*max_percent_movement[transform.value]/100, True )
        interpolate_midrows( maxcoords )

    elif transform == Transform.hsmile:

        #     _____________   _____________  
        #    /            /   \            \ 
        #   |            |     |            |
        #   |            |     |            |
        #   |            |     |            |
        #    \____________\   /____________/ 
        #         Min               Max      

        # Min
        apply_vert_arc( mincoords, leftcol,  settings.input.width*max_percent_movement[transform.value]/100, True )
        apply_vert_arc( mincoords, rightcol, settings.input.width*max_percent_movement[transform.value]/100, True )
        interpolate_midcols( mincoords )

        # Max
        apply_vert_arc( maxcoords, leftcol,  settings.input.width*max_percent_movement[transform.value]/100, False )
        apply_vert_arc( maxcoords, rightcol, settings.input.width*max_percent_movement[transform.value]/100, False )
        interpolate_midcols( maxcoords )

    elif transform == Transform.vshear:

        #   |\_____                   _____/|
        #   |      \_____       _____/      |
        #   |            \     /            |
        #   |             |   |             |
        #    \_____       |   |       _____/ 
        #          \_____ |   | _____/       
        #                \|   |/             
        #         Min               Max      

        # Min
        tilt_row( mincoords, toprow, settings.input.height*max_percent_movement[transform.value]/100, False )
        tilt_row( mincoords, botrow, settings.input.height*max_percent_movement[transform.value]/100, False )
        interpolate_midrows( mincoords )

        # Max
        tilt_row( maxcoords, toprow, settings.input.height*max_percent_movement[transform.value]/100, True )
        tilt_row( maxcoords, botrow, settings.input.height*max_percent_movement[transform.value]/100, True )
        interpolate_midrows( maxcoords )

    elif transform == Transform.hshear:

        #    ___________             ___________ 
        #    \          \           /          / 
        #     \          \         /          /  
        #      \          \       /          /   
        #       \          \     /          /    
        #        \__________\   /__________/     
        #           Min               Max       

        # Min
        tilt_col( mincoords, leftcol,  settings.input.width*max_percent_movement[transform.value]/100, False )
        tilt_col( mincoords, rightcol, settings.input.width*max_percent_movement[transform.value]/100, False )
        interpolate_midcols( mincoords )

        # Max
        tilt_col( maxcoords, leftcol,  settings.input.width*max_percent_movement[transform.value]/100, True )
        tilt_col( maxcoords, rightcol, settings.input.width*max_percent_movement[transform.value]/100, True )
        interpolate_midcols( maxcoords )

    elif transform == Transform.lshear:

        #        __________     _______________ 
        #       /          |    \              |
        #      /           |     \             |
        #     /            |      \            |
        #    /             |       \           |
        #   /______________|        \__________|
        #         Min                  Max      

        # Min
        tilt_col( mincoords, leftcol, settings.input.width*max_percent_movement[transform.value]/100, True )
        copy_nowarp_col( mincoords, rightcol )
        interpolate_midcols( mincoords )

        # Max
        tilt_col( maxcoords, leftcol, settings.input.width*max_percent_movement[transform.value]/100, False )
        copy_nowarp_col( maxcoords, rightcol )
        interpolate_midcols( maxcoords )

    elif transform == Transform.rshear:

        #    __________          _______________
        #   |          \        |              /
        #   |           \       |             / 
        #   |            \      |            /  
        #   |             \     |           /   
        #   |______________\    |__________/    
        #         Min                  Max      

        # Min
        copy_nowarp_col( mincoords, leftcol )
        tilt_col( mincoords, rightcol, settings.input.width*max_percent_movement[transform.value]/100, False )
        interpolate_midcols( mincoords )

        # Max
        copy_nowarp_col( maxcoords, leftcol )
        tilt_col( maxcoords, rightcol, settings.input.width*max_percent_movement[transform.value]/100, True )
        interpolate_midcols( maxcoords )

    elif transform == Transform.lcushion:

        #    _____________      _____________ 
        #    \            |    /             |
        #     |           |   |              |
        #     |           |   |              |
        #     |           |   |              |
        #    /____________|    \_____________|
        #         Min                Max      

        # Min
        apply_vert_arc( mincoords, leftcol, settings.input.width*max_percent_movement[transform.value]/100, False )
        copy_nowarp_col( mincoords, rightcol )
        interpolate_midcols( mincoords )

        # Max
        apply_vert_arc( maxcoords, leftcol, settings.input.width*max_percent_movement[transform.value]/100, True )
        copy_nowarp_col( maxcoords, rightcol )
        interpolate_midcols( maxcoords )

    elif transform == Transform.rcushion:

        #    ______________    _____________  
        #   |             /   |             \ 
        #   |            |    |              |
        #   |            |    |              |
        #   |            |    |              |
        #   |_____________\   |_____________/ 
        #         Min               Max       

        # Min
        copy_nowarp_col( mincoords, leftcol )
        apply_vert_arc( mincoords, rightcol, settings.input.width*max_percent_movement[transform.value]/100, True )
        interpolate_midcols( mincoords )

        # Max
        copy_nowarp_col( maxcoords, leftcol )
        apply_vert_arc( maxcoords, rightcol, settings.input.width*max_percent_movement[transform.value]/100, False )
        interpolate_midcols( maxcoords )

    elif transform == Transform.vmove:

        #                       _____________ 
        #     _____________    |             |
        #    |             |   |             |
        #    |             |   |             |
        #    |             |   |             |
        #    |             |   |_____________|
        #    |_____________|                  
        #          Min               Max      

        # Min
        for col in range(settings.dot.cols):
            for row in range(settings.dot.rows):
                copy_point( mincoords, col, row, 0, settings.input.height*max_percent_movement[transform.value]/100 )

        # Max
        for col in range(settings.dot.cols):
            for row in range(settings.dot.rows):
                copy_point( maxcoords, col, row, 0, -settings.input.height*max_percent_movement[transform.value]/100 )

    elif transform == Transform.hmove:

        #   _____________ 
        #  |             |
        #  |             |
        #  |             |
        #  |             |
        #  |_____________|
        #         Min         
        #     _____________ 
        #    |             |
        #    |             |
        #    |             |
        #    |             |
        #    |_____________|
        #         Max     

        # Min
        for col in range(settings.dot.cols):
            for row in range(settings.dot.rows):
                copy_point( mincoords, col, row, -settings.input.width*max_percent_movement[transform.value]/100, 0 )

        # Max
        for col in range(settings.dot.cols):
            for row in range(settings.dot.rows):
                copy_point( maxcoords, col, row, settings.input.width*max_percent_movement[transform.value]/100, 0 )

    elif transform == Transform.vscale:

        #                       _____________ 
        #                      |             |
        #     _____________    |             |
        #    |             |   |             |
        #    |             |   |             |
        #    |_____________|   |             |
        #                      |             |
        #                      |_____________|
        #          Min               Max      

        # Min
        copy_point( mincoords, leftcol,  toprow, 0,  settings.input.height*max_percent_movement[transform.value]/100 )
        copy_point( mincoords, rightcol, toprow, 0,  settings.input.height*max_percent_movement[transform.value]/100 )
        copy_point( mincoords, leftcol,  botrow, 0, -settings.input.height*max_percent_movement[transform.value]/100 )
        copy_point( mincoords, rightcol, botrow, 0, -settings.input.height*max_percent_movement[transform.value]/100 )
        interpolate_row( mincoords, toprow )
        interpolate_row( mincoords, botrow )
        interpolate_midrows( mincoords )

        # Max
        copy_point( maxcoords, leftcol,  toprow, 0, -settings.input.height*max_percent_movement[transform.value]/100 )
        copy_point( maxcoords, rightcol, toprow, 0, -settings.input.height*max_percent_movement[transform.value]/100 )
        copy_point( maxcoords, leftcol,  botrow, 0,  settings.input.height*max_percent_movement[transform.value]/100 )
        copy_point( maxcoords, rightcol, botrow, 0,  settings.input.height*max_percent_movement[transform.value]/100 )
        interpolate_row( maxcoords, toprow )
        interpolate_row( maxcoords, botrow )
        interpolate_midrows( maxcoords )

    elif transform == Transform.hscale:

        #     ___________    _______________ 
        #    |           |  |               |
        #    |           |  |               |
        #    |           |  |               |
        #    |           |  |               |
        #    |___________|  |_______________|
        #         Min              Max       

        # Min
        copy_point( mincoords, leftcol,  toprow,  settings.input.width*max_percent_movement[transform.value]/100, 0 )
        copy_point( mincoords, leftcol,  botrow,  settings.input.width*max_percent_movement[transform.value]/100, 0 )
        copy_point( mincoords, rightcol, toprow, -settings.input.width*max_percent_movement[transform.value]/100, 0 )
        copy_point( mincoords, rightcol, botrow, -settings.input.width*max_percent_movement[transform.value]/100, 0 )
        interpolate_row( mincoords, toprow )
        interpolate_row( mincoords, botrow )
        interpolate_midrows( mincoords )

        # Max
        copy_point( maxcoords, leftcol,  toprow, -settings.input.width*max_percent_movement[transform.value]/100, 0 )
        copy_point( maxcoords, leftcol,  botrow, -settings.input.width*max_percent_movement[transform.value]/100, 0 )
        copy_point( maxcoords, rightcol, toprow,  settings.input.width*max_percent_movement[transform.value]/100, 0 )
        copy_point( maxcoords, rightcol, botrow,  settings.input.width*max_percent_movement[transform.value]/100, 0 )
        interpolate_row( maxcoords, toprow )
        interpolate_row( maxcoords, botrow )
        interpolate_midrows( maxcoords )

    return ( maxcoords, mincoords )




def copy_point( fmap:list, col:int, row:int, x_delta:float, y_delta:float ):
    # Copies a point from the nowarp forward map and adds in the deltas to move it to a new position.
    offset = row*settings.dot.cols + col
    fmap[offset] = ( nowarp[offset][0]+x_delta, nowarp[offset][1]+y_delta )




def apply_horz_arc( fmap:list, row:int, c:int, smile_arc:bool ):
    # Create horizontal arc using a formula for 'parabolas with vertex at origin'
    #
    #                 y
    #                 ^
    #                 |
    #                 |
    #                 |
    #                 |
    # <-----.---------+---------.-----> x
    #        .        |        .
    #           .     |     .
    #               . c .
    #                 |
    #        2        |
    #  y = ax + c     v
    #
    # Where c:         the height at the top of the curve (curve depth)
    #       smile_arc: True=smile, False=frown

    x = settings.input.width / 2
    y = 0
    a = (y-c) / (x*x)
    if not smile_arc:
        c = -c
        a = -a
    for i in range(settings.dot.cols):
        offset = row*settings.dot.cols + i
        x = nowarp[offset][0] - settings.input.width/2
        y = int( round( a*(x*x) + c ) )
        fmap[offset] = ( nowarp[offset][0], nowarp[offset][1]+y )




def apply_vert_arc( fmap:list, col:int, c:int, left_arc:bool ):
    # Create vertical arc using a formula for 'parabolas with vertex at origin'
    #
    #                 y
    #                 ^
    #                 |
    #                 .
    #               . |
    #              .  |
    #             .   |
    # <-----------c---+--------------> x
    #             .   |
    #              .  |
    #               . |
    #                 .
    #                 |
    #        2        v
    #  x = ay + c
    #
    # Where c:            width of the curve (curve depth)
    #       arc_to_right: True then arc is curved like a 'C' or else False means curved like a 'D'

    x = 0
    y = settings.input.height / 2
    a = (x-c) / (y*y)
    if left_arc:
        c = -c
        a = -a
    for i in range(settings.dot.rows):
        offset = i*settings.dot.cols + col
        y = (settings.input.height-nowarp[offset][1]) - settings.input.height/2
        x = int( round( a*(y*y) + c ) )
        fmap[offset] = ( nowarp[offset][0]+x, nowarp[offset][1] )




def tilt_row( fmap:list, row:int, max_pixel_movement:int, tilt_up:bool ):
    # Tilt row up (/) or down (\) where the end-points move by max_pixel_movement.
    step = (max_pixel_movement*2) / (settings.dot.cols-1)
    if tilt_up:
        start = max_pixel_movement
        step = -step
    else:
        start = -max_pixel_movement
    for i in range(settings.dot.cols):
        delta = start + i*step
        offset = row*settings.dot.cols + i
        fmap[offset] = ( nowarp[offset][0], nowarp[offset][1]+delta )




def tilt_col( fmap:list, col:int, max_pixel_movement:int, tilt_forward:bool ):
    # Tilt column forward (/) or backward (\) where the end-points move by max_pixel_movement.
    step = (max_pixel_movement*2) / (settings.dot.rows-1)
    if tilt_forward:
        start = max_pixel_movement
        step = -step
    else:
        start = -max_pixel_movement
    for i in range(settings.dot.rows):
        delta = start + i*step
        offset = i*settings.dot.cols + col
        fmap[offset] = ( nowarp[offset][0]+delta, nowarp[offset][1] )




def copy_nowarp_row( fmap:list, row:int ):
    # Copy row as-is from the nowarp forward map.
    for i in range(settings.dot.cols):
        offset = row*settings.dot.cols + i
        fmap[offset] = nowarp[offset]




def copy_nowarp_col( fmap:list, col:int ):
    # Copy column as-is from the nowarp forward map.
    for i in range(settings.dot.rows):
        offset = i*settings.dot.cols + col
        fmap[offset] = nowarp[offset]




def interpolate_row( fmap:list, row:int ):
    # Interpolates a row between its left and right points.
    num_segments = settings.dot.cols - 1
    delta = int( round( (fmap[row*settings.dot.cols+rightcol][0] - fmap[row*settings.dot.cols+leftcol][0]) / num_segments ) )
    for col in range(1,num_segments):
        fmap[row*settings.dot.cols+col] = ( fmap[row*settings.dot.cols+leftcol][0]+(delta*col), fmap[row*settings.dot.cols+leftcol][1] )




def interpolate_col( fmap:list, col:int ):
    # Interpolates a col between its top and bottom points.
    num_segments = settings.dot.rows - 1
    delta = int( round( (fmap[botrow*settings.dot.cols+col][1] - fmap[toprow*settings.dot.cols+col][1]) / num_segments ) )
    for row in range(1,num_segments):
        fmap[row*settings.dot.cols+col] = ( fmap[toprow*settings.dot.cols+col][0], fmap[toprow*settings.dot.cols+col][1]+(delta*row) )




def interpolate_midrows( fmap:list ):
    for col in range(settings.dot.cols):
        interpolate_col( fmap, col )




def interpolate_midcols( fmap:list ):
    for row in range(settings.dot.rows):
        interpolate_row( fmap, row )




def create_files( file_prefix:str, file_suffix:str, source:list, target:list ) -> int:
    if not file_suffix == "":
        file_suffix = f"_{file_suffix}"

    # Calculate coefficients
    coeff_file = f"{results_path}{file_prefix}{file_suffix}_coefficients.csv"
    math_file  = f"{results_path}{file_prefix}{file_suffix}_coefficients_math.txt"
    A,B = calculate_coefficients( 4, source, target, math_file )

    # Calculate delays
    min_delay,out_delay,max_delay = calculate_output_line_delay( settings, A, B )
    hsync_delay,vsync_delay = calculate_sync_delays( settings, out_delay )

    # Save coeff file with delays
    save_coefficients_csv( A, B, coeff_file, None, min_delay, out_delay, max_delay, hsync_delay, vsync_delay )

    # Show results
    print( f"{' ':<7}" + f"{coeff_file:<46}" + f"OutputLineDelay={out_delay},{min_delay}-{max_delay}. SyncDelays={hsync_delay},{vsync_delay}", flush=True )
    print( f"{' ':<7}" + f"{math_file:<46}", flush=True )

    # Create forward map files (for reference only).
    forward_map_file = f"{results_path}{file_prefix}{file_suffix}_forward_map.csv"
    save_forward_map_csv( source, target, forward_map_file )
    print( f"{' ':<7}" + f"{forward_map_file:<46}", flush=True )

    # Create image files that show the forward map (for visual reference).
    image_file = f"{results_path}{file_prefix}{file_suffix}_forward_map.png"
    save_forward_map_image( source, target, (settings.input.width,settings.input.height), (settings.dot.cols,settings.dot.rows), image_file, f"{file_prefix}{file_suffix}" )
    print( f"{' ':<7}" + f"{image_file:<46}", flush=True )




if __name__ == "__main__":
    main( )



