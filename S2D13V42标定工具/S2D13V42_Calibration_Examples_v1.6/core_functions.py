'''
core_functions.py
(C)SEIKO EPSON CORPORATION 2023,2025. All rights reserved.
'''




import os
import csv
import math
import cv2                      # pip install opencv-python
import numpy as np              # pip install numpy
from   enum import Enum




results_path = "results\\"
coeff_power = [ 4, 15, 15, 25, 25, 25, 36, 36, 36, 36, 46, 46, 46, 46, 46, 46 ]

class Transform(Enum):
    # ---- SOFTWARE TRANSFORMS ----
    vtrap    = 0   # Vert Trapezium
    htrap    = 1   # Horz Trapezium
    vcushion = 2   # Vert Pincushion
    hcushion = 3   # Horz Pincushion
    vsmile   = 4   # Vert Smile
    hsmile   = 5   # Horz Smile
    vshear   = 6   # Vert Shear
    hshear   = 7   # Horz Shear
    lshear   = 8   # Left Shear
    rshear   = 9   # Right Shear
    lcushion = 10  # Left Pincushion
    rcushion = 11  # Right Pincushion
    vmove    = 12  # Vert Move
    hmove    = 13  # Horz Move
    vscale   = 14  # Vert Scaling
    hscale   = 15  # Horz Scaling

transform_name = [
    "Vert Trapezium",
    "Horz Trapezium",
    "Vert Pincushion",
    "Horz Pincushion",
    "Vert Smile",
    "Horz Smile",
    "Vert Shear",
    "Horz Shear",
    "Left Shear",
    "Right Shear",
    "Left Pincushion",
    "Right Pincushion",
    "Vert Move",
    "Horz Move",
    "Vert Scaling",
    "Horz Scaling",
]

                          # vtrap    htrap    vcushion hcushion vsmile   hsmile   vshear   hshear   lshear   rshear   lcushion rcushion vmove    hmove    vscale   hscale
step_percent            = [ 0.125,   0.125,   0.125,   0.125,   0.125,   0.125,   0.125,   0.125,   0.125,   0.125,   0.125,   0.125,   0.125,   0.125,   0.125,   0.125 ] # this represents how much each step towards max (100%) or min (-100%)
max_percent_movement    = [ 1.5,     1.0,     3.0,     3.0,     8.0,     2.0,     2.0,     2.0,     2.0,     2.0,     3.0,     3.0,     2.0,     2.0,     1.0,     1.0   ] # max pixel movement = (this/100*height) or (this/100*width)




def create_results_directory( ):
    if not os.path.exists(results_path):
        os.makedirs( results_path )




def create_calibration_dot_coordinates( settings, display, use_starts:bool ):
    dr         = settings.idr if display=="input" else settings.odr
    dot_width  = settings.dot.size if display=="input" else (settings.dot.size*settings.odr.width)/settings.idr.width
    dot_height = settings.dot.size if display=="input" else (settings.dot.size*settings.odr.height)/settings.idr.height
    xstart     = dr.xstart if use_starts else 0
    ystart     = dr.ystart if use_starts else 0
    stepx      = dr.width  // (settings.dot.cols-1)
    stepy      = dr.height // (settings.dot.rows-1)
    outer_startx = xstart + dot_width/2
    outer_starty = ystart + dot_height/2
    inner_startx = xstart + dr.width/2  - stepx*(settings.dot.cols//2-1)
    inner_starty = ystart + dr.height/2 - stepy*(settings.dot.rows//2-1)
    outer_endx   = xstart + dr.width  - dot_width/2
    outer_endy   = ystart + dr.height - dot_height/2
    coords  = []

    cy = outer_starty
    for y in range( 0, settings.dot.rows ):
        if y == 1:                         cy = inner_starty
        elif y == settings.dot.rows-1:     cy = outer_endy
        cx = outer_startx
        for x in range( 0, settings.dot.cols ):
            if x == 1:                     cx = inner_startx
            elif x == settings.dot.cols-1: cx = outer_endx
            coords += [(cx,cy)]
            cx += stepx
        cy += stepy

    return coords




def create_blank_image( width:int, height:int ) -> np.ndarray:
    image = np.zeros( (height,width,3), np.uint8 )
    return image




def create_calibration_image( width:int, height:int, cols:int, rows:int, dotsize:int, coords:list ) -> np.ndarray:
    halfdot = dotsize // 2

    image = np.zeros( (height,width,3), np.uint8 )
    for coord in coords:
        cx = int( coord[0] )
        cy = int( coord[1] )
        cv2.rectangle( image, (cx-halfdot,cy-halfdot), (cx+halfdot,cy+halfdot), (255,255,255), -1 )

    return image




def save_image( image:np.ndarray, image_filename:str, verbose:bool=False ):
    cv2.imwrite( image_filename, image )
    if verbose:
        print( f" Created image file: {image_filename}" )




def save_forward_map_csv( source:list, target:list, fmap_filename:str, verbose:bool=False ):
    if type(source) is list:
        num_points = len(source)
    else:
        num_points = source.size // 2

    with open(fmap_filename,"w") as f:
        for d in range(num_points):
            f.write( f"{source[d][0]:.6f},{source[d][1]:.6f},{target[d][0]},{target[d][1]}\n" )
    if verbose:
        print( f"   Created {fmap_filename}              (contains forward map)" )




def save_forward_map_image( source:list, target:list, original_image_size:tuple, dots:tuple, image_filename:str, header_text:str="", verbose:bool=False ):
    num_points = len(source)
    w,h = original_image_size
    cols,rows = dots
    dotsize = 15
    halfdot = dotsize // 2
    margin = int( h*0.6 )     # Add a margin because forward maps can go off the edges
    source_color = [ (0,0,224), (0,224,0), (224,0,0), (224,224,0), (224,0,224) ]
    target_color = [ (0,0,255), (0,255,0), (255,0,0), (255,255,0), (255,0,255) ]

    image = np.full( (h+margin*2,w+margin*2,3), 0x00, np.uint8 )
    cv2.putText( image, header_text, (margin//3,margin//3), cv2.FONT_HERSHEY_DUPLEX, 1.0, (128,128,128), 1 )
    cv2.rectangle( image, (margin,margin), (w+margin,h+margin), (128,128,128), 1 )

    for d in reversed(range(num_points)):
        sx = int( source[d][0] + margin )
        sy = int( source[d][1] + margin )
        tx = int( target[d][0] + margin )
        ty = int( target[d][1] + margin )
        color = int(d/cols) % len(source_color)
        cv2.line( image, (sx,sy), (tx,ty), source_color[color], 1 )
        cv2.rectangle( image, (tx-halfdot,ty-halfdot), (tx-halfdot+dotsize,ty-halfdot+dotsize), target_color[color], -1 )

    cv2.imwrite( image_filename, image )
    if verbose:
        print( f" Created calibration image file: {image_filename}" )




def load_forward_map_csv( fmap_filename:str, verbose:bool=False ) -> tuple:
    source = []
    target = []
    with open(fmap_filename) as csv_file:
        csv_reader = csv.reader( csv_file, delimiter="," )
        for row in csv_reader:
            source.append( [float(row[0]),float(row[1])] )
            target.append( [float(row[2]),float(row[3])] )
    if verbose:
        print( f"\n1. Loading forward map file: {fmap_filename}\n\n" )
    return ( source, target )



#Calculates the polynomial coefficients
#porder determines the poloynomial order used (2nd, 3rd, or 4th)
#-----------------------------------------------------------------------------------------
def calculate_coefficients( porder:int, source:list, target:list, math_filename:str=None ) -> tuple:
    
    #set the number of coefficients to calculate based on the polynomial order
    if porder==2:
        nCoeffs = 6
    elif porder==3:
        nCoeffs = 10
    else:
        nCoeffs = 15
    
    if math_filename == None:
        math_file = None
    else:
        math_file = open( math_filename, "w" )
        
    try:
        write_matrix( "source", source, math_file )
        write_matrix( "target", target, math_file )
        if type(source) is list:
            num_points = len(source)
        else:
            num_points = source.size // 2
        
        #setup the polynomial powers based on the selected polynomial order
        if porder==4:
            p_powers = np.array( [[0,0],[0,1],[1,0],[1,1],[0,2],[2,0],[1,2],[2,1],[0,3],[3,0],[1,3],[2,2],[3,1],[0,4],[4,0]] )
        elif porder==3:
            p_powers = np.array( [[0,0],[0,1],[1,0],[1,1],[0,2],[2,0],[1,2],[2,1],[0,3],[3,0]] )
        elif porder==2:
            p_powers = np.array( [[0,0],[0,1],[1,0],[1,1],[0,2],[2,0]] )
            
        write_matrix( "p_powers", p_powers, math_file )

        # Overall formula: (D' = D transposed)
        # A = inv( D' D ) D' U
        # B = inv( D' D ) D' V

        # D
        D = np.zeros( (num_points,nCoeffs) )
        for r in range(num_points):
            for c in range(nCoeffs):
                D[r,c] = (float(target[r][0]) ** p_powers[c,0]) * (float(target[r][1]) ** p_powers[c,1])
        write_matrix( "D", D, math_file )

        # D'
        Dt = D.transpose( )
        write_matrix( "D'", Dt, math_file )

        # U and V
        U = np.zeros( (num_points,1) )
        V = np.zeros( (num_points,1) )
        for r in range(num_points):
            U[r,0] = source[r][0]
            V[r,0] = source[r][1]
        write_matrix( "U", U, math_file )
        write_matrix( "V", V, math_file )

        # S1 = matrix_multiply(D',D)
        S1 = Dt.dot( D )
        write_matrix( "S1", S1, math_file )

        # L = matrix_inverse(S1)
        L = np.linalg.inv( S1 )
        write_matrix( "L", L, math_file )

        # S2 = matrix_multiply(D',U)
        S2 = Dt.dot( U )
        write_matrix( "S2", S2, math_file )

        # S3 = matrix_multiply(D',V)
        S3 = Dt.dot( V )
        write_matrix( "S3", S3, math_file )

        # A = matrix_multiply(L,S2)
        Af = L.dot( S2 )

        # B = matrix_multiply(L,S3)
        Bf = L.dot( S3 )
    except Exception as e:
        # IMPORTANT NOTE: There can be rare circumstances that a matrix multiply (.dot()) may fail,
        # so it's important to catch these and exit gracefully (our example of using exit() is not
        # graceful).
        exit( f"\nERROR:   Matrix multiply failed in calculate_coefficients()\nDETAILS: {e}" )


    # always use "15" so that unused coefficients for 2nd or 3rd order polynomials will be
    # populated with "zero"
    A = [0] * 15
    B = [0] * 15

    # Convert each coefficient from floating point to integer values
    for i in range(nCoeffs):
        A[i] = convert_coefficient_to_int( i, Af[i,0] )
        B[i] = convert_coefficient_to_int( i, Bf[i,0] )
        
    
    write_matrix( "A", A, math_file )
    write_matrix( "B", B, math_file )

    if not math_file == None:
        math_file.close( )
    return ( A, B )




#converts the floating point coefficients to integer values
def convert_coefficient_to_int( index:int, value:float ) -> int:
    return int( round(value*(2**coeff_power[index])) )




#error check that the coefficient is in the allowable range
def error_check_coefficient( order, a, b ):
    
    #Error flag
    is_error = False
    
    #these are the minimum and maximum ranges for each coefficient
    a_min = np.array( [-65536, -131072, -65536, -262144, -524288, -131072, -2097152, -1048576, -4194304, -524288, -8388608, -4194304, -2097152, -16777216, -1048576] )
    a_max = np.array( [65535, 131071, 65535, 262143, 524287, 131071, 2097151, 1048575, 4194303, 524287, 8388607, 4194303, 2097151, 16777215, 1048575] )
    b_min = np.array( [-65536, -65536, -65536, -131072, -262144, -65536, -1048576, -524288, -2097152, -262144, -4194304, -2097152, -1048576, -8388608, -524288] )
    b_max = np.array( [65535, 65535, 65535, 131071, 262143, 65535, 1048575, 524287, 2097151, 262143, 4194303, 2097151, 1048575, 8388607, 524287] )
    
    RED   = "\033[31m"
    RESET = "\033[0m"
    
    #buffer for making coefficient status table data
    a_status = ""
    b_status = ""
    
    for i in range(15):
        #based on the index, test each coefficient to make sure it is within range
        #test A coefficients 
        if a[i]<a_min[i] or a[i]>a_max[i]:
            is_error = True
            a_status = a_status + "   X"
        else:
            a_status = a_status + "   \u2713"
        
        #test B coefficients 
        if b[i]<b_min[i] or b[i]>b_max[i]:
            b_status = b_status + "   X"
            is_error = True
        else:
            b_status = b_status + "   \u2713"

    #make headings and print table data
    if order==2:
        print( "\n   2nd Order Coefficients -- Value Check" )
    elif order==3:
        print( "\n   3rd Order Coefficients -- Value Check" )
    else:
        print( "\n   4th Order Coefficients -- Value Check" )
        
    print ( "   ----------------------------------------------------------" )
    print ( "   A0  A1  A2  A3  A4  A5  A6  A7  A8  A9 A10 A11 A12 A13 A14" )
    print ( "", a_status )
    print ( "   B0  B1  B2  B3  B4  B5  B6  B7  B8  B9 B10 B11 B12 B13 B14" )
    print ( "", b_status )
    print ( "\n" )
    
    #if any coefficient is out of range, print a warning
    if is_error == True:
        print ( f"\n   {RED}WARNING: Coefficient out of range!!!{RESET}\n" )




def create_coefficient_register_values( buffer:int, A:list, B:list, out_delay:int=None, hsync_delay:int=None, vsync_delay:int=None ) -> list:

    #these are the bitmasks for the A and B coefficient upper registers
    #they are needed to adjust the 2's complement values for negative coefficients
    #to match the expected register values
    a_mask = np.array( [0x0001, 0x0003, 0x0001, 0x0007, 0x000F, 0x0003, 0x003F, 0x001F, 0x007F, 0x000F, 0x00FF, 0x007F, 0x003F, 0x01FF, 0x001F] )
    b_mask = np.array( [0x0001, 0x0001, 0x0001, 0x0003, 0x0007, 0x0001, 0x001F, 0x000F, 0x003F, 0x0007, 0x007F, 0x003F, 0x001F, 0x00FF, 0x000F] )
    
    sequence = []

    if not hsync_delay == None:
        sequence.append( (0x3018,hsync_delay) )
    if not vsync_delay == None:
        sequence.append( (0x301A,vsync_delay) )
    if not out_delay == None:
        sequence.append( (0x4006,out_delay) )

    #starting registers for Coefficient A and Coefficient B
    if buffer == 0:
        A_reg_start = 0x5004
        B_reg_start = 0x5040
    else:
        A_reg_start = 0x6000
        B_reg_start = 0x603C

    #generate the register values for Coefficient A
    for i,value in enumerate(A):
        value = np.uint32(int(value) & 0xFFFFFFFF)
        sequence.append( (A_reg_start+(i*4),value&0xFFFF) )
        sequence.append( (A_reg_start+(i*4)+2,(value>>16)&a_mask[i]) )
 
    #generate the register values for Coefficient B
    for i,value in enumerate(B):
        value = np.uint32(int(value) & 0xFFFFFFFF)
        sequence.append( (B_reg_start+(i*4),value&0xFFFF) )
        sequence.append( (B_reg_start+(i*4)+2,(value>>16)&b_mask[i]) )

    return sequence




def save_coefficients_csv( A:list, B:list, coeff_filename:str, reg_filename:str, min_delay:int=None, out_delay:int=None, max_delay:int=None, hsync_delay:int=None, vsync_delay:int=None, verbose:bool=False ):
    # Save a CSV containing coefficient values
    if not coeff_filename==None:
        with open(coeff_filename,"w") as f:
            f.write( "# Line 1 contains 'a' coefficients (a0-a14); line 2 contains 'b' coefficients (b0-b14)\n" )
            for i,n in enumerate(A):
                if i > 0:
                    f.write( "," )
                f.write( f"{n}" if type(A) is list else f"{n[0]}" )
            f.write( "\n" )
            for i,n in enumerate(B):
                if i > 0:
                    f.write( "," )
                f.write( f"{n}" if type(B) is list else f"{n[0]}" )
            f.write( "\n" )
            if not min_delay==None:
                f.write( f"{min_delay},{out_delay},{max_delay},{hsync_delay},{vsync_delay}\n" )
        if verbose:
            print( f"   Created {coeff_filename}             (contains coefficients values)" )

    # Save a CSV containing coefficient register values
    if not reg_filename==None:
        with open(reg_filename,"w") as f:
            f.write( "# REGISTER,VALUE (following uses REG[5004]-REG[507A] for Buffer 0, please use REG[6000]-REG[6076] for Buffer 1)\n" )
            sequence = create_coefficient_register_values( 0, A, B, out_delay, hsync_delay, vsync_delay )
            for i in range(len(sequence)):
                f.write( f"0x{sequence[i][0]:04X},0x{sequence[i][1]:04X}\n" )
        if verbose:
            print( f"   Created {reg_filename}  (contains coefficients register values)" )




def load_coefficients_csv( coeff_filename:str, verbose:bool=False ) -> tuple:
    if os.path.isfile(coeff_filename) is False:
        exit( f"\nERROR: Could not find input coefficients '{coeff_filename}' file!" )

    with open(coeff_filename) as f:
        lines = f.readlines( )

    if verbose:
        print( f" Loading {coeff_filename}" )

    A = [ float(n) for n in lines[1].split(",") ]
    B = [ float(n) for n in lines[2].split(",") ]

    if len(lines) == 3:
        return ( A, B, 0, 0, 0 )

    delays = [ int(n) for n in lines[3].split(",") ]
    min_delay   = delays[0]
    out_delay   = delays[1]
    max_delay   = delays[2]
    #hsync_delay = delays[3]
    #vsync_delay = delays[4]
    return ( A, B, min_delay, out_delay, max_delay )




def calculate_output_line_delay( settings, A:list, B:list ) -> tuple:
    if settings.input.htotal==0:  exit( "\nERROR: Input Horizontal Total cannot be zero!" )
    if settings.input.vtotal==0:  exit( "\nERROR: Input Vertical Total cannot be zero!" )
    if settings.idr.width==0:     exit( "\nERROR: IDR Width cannot be zero!" )
    if settings.output.height==0: exit( "\nERROR: Output Height cannot be zero!" )

    mhz  = 1000000
    dmin = [0] * settings.output.height
    dmax = [0] * settings.output.height
    P    = [0] * settings.output.width
    lines_total = int( 204800 / (16*math.ceil(settings.idr.width/16.0)) )
    t_line_in  = settings.input.htotal  / (settings.clocks.clkrx/mhz)
    t_line_out = settings.output.htotal / (settings.clocks.clktx/mhz)
    backmap = create_backward_map( settings, A, B )

    for y in range(settings.output.height):
        nP = 0
        for x in range(settings.output.width):
            xx = int( backmap[x,y,0] )
            yy = int( backmap[x,y,1] )
            if xx>0 and xx<=settings.idr.width and yy>0 and yy<=settings.idr.height:
                P[nP] = yy
                nP = nP + 1

        if nP == 0:
            dmin[y] = 1
            dmax[y] = int( settings.idr.height )
        else:
            # Calculate dmin[n] and dmax[n]
            line_max = P[0]
            line_min = P[0]
            for i in range(1,nP):
                if P[i] > line_max:
                    line_max = P[i]
                if P[i] < line_min:
                    line_min = P[i]
            line_max = line_max + 2
            line_min = line_min - 1

            if line_max > settings.idr.height-1:
                line_max = settings.idr.height - 1
            if line_min < 0:
                line_min = 0

            Ti = (line_max+1) * t_line_in
            To = y * t_line_out
            dmin[y] = int( math.ceil((Ti-To)/t_line_in) )
            if dmin[y] < 1:
                dmin[y] = 1

            buf_max = lines_total + line_min - int(math.ceil(t_line_out/t_line_in))
            if buf_max > settings.idr.height:
                buf_max = buf_max + settings.input.vtotal - settings.idr.height
            Tm = buf_max * t_line_in
            dmax[y] = int( (Tm-To)/t_line_in )
            if dmax[y] > settings.idr.height:
                dmax[y] = settings.idr.height

    output_line_delay_min = dmin[0]
    output_line_delay_max = dmax[0]
    for y in range(1,settings.output.height):
        if dmin[y] > output_line_delay_min:
            output_line_delay_min = dmin[y]
        if dmax[y] < output_line_delay_max:
            output_line_delay_max = dmax[y]
    output_line_delay = np.uint32( (output_line_delay_min+output_line_delay_max) / 2 )

    if output_line_delay_min > output_line_delay_max:
        exit( f"\nERROR: S2D13V42 line buffer is not large enough for the given coefficients!" )

    return ( output_line_delay_min, output_line_delay, output_line_delay_max )




def calculate_sync_delays( settings, output_line_delay:int ) -> tuple:
    io_sync_delay = ( ( (settings.input.vsyncwidth+settings.input.vbackporch+settings.idr.ystart+output_line_delay+1) * settings.input.htotal - settings.input.hfrontporch - settings.input.width + settings.idr.xstart + settings.idr.width )
                    - ( (settings.output.vsyncwidth+settings.output.vbackporch) * settings.output.htotal + settings.output.hsyncwidth + settings.output.hbackporch )
                    * ( float(settings.clocks.clkrx) / settings.clocks.clktx ) )
    horz_delay = np.uint32( io_sync_delay % settings.input.htotal )
    vert_delay = np.uint32( io_sync_delay / settings.input.htotal )
    return ( horz_delay, vert_delay )




def create_backward_map( settings, A:list, B:list ):
    div = [-4, -15, -15, -25, -25, -25, -36, -36, -36, -36, -46, -46, -46, -46, -46]
    m = np.zeros( (settings.output.width,settings.output.height,2) )        # backmap; 2 represents the x map and y map
    a = np.zeros( 15, dtype=float )
    b = np.zeros( 15, dtype=float )
    xy = np.array( [[0],[0],[1]], dtype=float )
    xs0 = float(settings.nonar.region0xstart)
    ys0 = float(settings.nonar.region0ystart)
    xe0 = float(settings.nonar.region0width)  + xs0
    ye0 = float(settings.nonar.region0height) + ys0
    xs1 = float(settings.nonar.region1xstart)
    ys1 = float(settings.nonar.region1ystart)
    xe1 = float(settings.nonar.region1width)  + xs1
    ye1 = float(settings.nonar.region1height) + ys1
    non_ar0 = (settings.nonar.region0width!=0) and (settings.nonar.region0height!=0)
    non_ar1 = (settings.nonar.region1width!=0) and (settings.nonar.region1height!=0)
    
    # Set up global transform matrix
    g = [ [settings.gt.a11,settings.gt.a12,settings.gt.a13],
          [settings.gt.a21,settings.gt.a22,settings.gt.a23],
          [            0.0,            0.0,            1.0] ]
    l = [ [settings.lt.a11,settings.lt.a12,settings.lt.a13],
          [settings.lt.a21,settings.lt.a22,settings.lt.a23],
          [            0.0,            0.0,            1.0] ]
    
    # Get warp coefficients
    for i in range(15):
        scale = pow( 2, div[i] )
        a[i] = A[i] * scale
        b[i] = B[i] * scale

    # Do calculations
    for y in range(settings.output.height):
        for x in range(settings.output.width):

            # Polynomial used in Tyee:
            # x' = A0 + A1*y + A2*x + A3*x*y + A4*(y^2) + A5*(x^2) + A6*x*(y^2) + A7*(x^2)*y + A8*(y^3) + A9*(x^3) + A10*x*(y^3) + A11*(x^2)*(y^2) + A12*(x^3)*y + A13*(y^4) + A14*(x^4)
            # y' = B0 + B1*y + B2*x + B3*x*y + B4*(y^2) + B5*(x^2) + B6*x*(y^2) + B7*(x^2)*y + B8*(y^3) + B9*(x^3) + B10*x*(y^3) + B11*(x^2)*(y^2) + B12*(x^3)*y + B13*(y^4) + B14*(x^4)
            xy[0,0] = float( a[0] + a[1]*y + a[2]*x + a[3]*x*y + a[4]*y*y + a[5]*x*x + a[6]*x*y*y + a[7]*x*x*y + a[8]*y*y*y + a[9]*x*x*x + a[10]*x*y*y*y + a[11]*x*x*y*y + a[12]*x*x*x*y + a[13]*y*y*y*y + a[14]*x*x*x*x )
            xy[1,0] = float( b[0] + b[1]*y + b[2]*x + b[3]*x*y + b[4]*y*y + b[5]*x*x + b[6]*x*y*y + b[7]*x*x*y + b[8]*y*y*y + b[9]*x*x*x + b[10]*x*y*y*y + b[11]*x*x*y*y + b[12]*x*x*x*y + b[13]*y*y*y*y + b[14]*x*x*x*x )
    
            success = True
            try:
                xy = g.dot( xy )
            except:
                success = False
    
            if success:
                if not (non_ar0 and xy[0,0]>=xs0 and xy[0,0]<xe0 and xy[1,0]>=ys0 and xy[1,0]<ye0) and not (non_ar1 and xy[0,0]>=xs1 and xy[0,0]<xe1 and xy[1,0]>=ys1 and xy[1,0]<ye1):
                    try:
                        xy = l.dot( xy )
                    except:
                        success = False
                    if success:
                        if (non_ar0 and xy[0,0]>=xs0 and xy[0,0]<xe0 and xy[1,0]>=ys0 and xy[1,0]<ye0) or (non_ar1 and xy[0,0]>=xs1 and xy[0,0]<xe1 and xy[1,0]>=ys1 and xy[1,0]<ye1):
                            # Use invalid pixel color
                            xy[0,0] = -10000
                            xy[1,0] = -10000

            m[x,y,0] = xy[0,0]
            m[x,y,1] = xy[1,0]
        if (y%50) == 0:
            print( f"\r  Backmap {y/settings.output.height*100:.0f}%  \r", end="", flush=True )
    print( f"\r  Backmap 100%  \r\n", end="", flush=True )

    return m




def linear_interpolate( transform:Transform, factor:int, baseline_A:list, baseline_B:list, baseline_out_delay ) -> tuple:
    nowarp_A,nowarp_B,_,nowarp_out_delay,_ = load_coefficients_csv( f"{results_path}nowarp_coefficients.csv" )
    if factor > 0:
        warped_A,warped_B,_,warped_out_delay,_ = load_coefficients_csv( f"{results_path}{transform.name}_max_coefficients.csv" )
    else:
        warped_A,warped_B,_,warped_out_delay,_ = load_coefficients_csv( f"{results_path}{transform.name}_min_coefficients.csv" )

    num_coeffs = len( nowarp_A )
    A = [None] * num_coeffs
    B = [None] * num_coeffs
    percent = abs(factor) / 100
    for i in range(num_coeffs):
        A[i] = int( round( baseline_A[i] + ((warped_A[i]-nowarp_A[i])*percent) ) )
        B[i] = int( round( baseline_B[i] + ((warped_B[i]-nowarp_B[i])*percent) ) )
    out_delay = int( round( baseline_out_delay + ((warped_out_delay-nowarp_out_delay)*percent) ) )

    return ( A, B, out_delay )




def write_matrix( name:str, m, math_file=None ):
    np.set_printoptions( linewidth=np.inf )
    arr = np.array( m )
    dim = str(arr.shape)[1:-1].replace(" ","")
    if math_file == None:
        print( f"{name}[{dim}] =\n{arr}\n\n\n" )
    else:
        math_file.write( f"{name}[{dim}] =\n{arr}\n\n\n" )




def is_float( str:any ) -> bool:
    if str is None:
        return False
    try:
        float( str )
        return True
    except ValueError:
        return False



