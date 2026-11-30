'''
generate_forward_map.py
(C)SEIKO EPSON CORPORATION 2023,2025. All rights reserved.
'''




import sys
import os
import cv2                      # pip install opencv-python
import numpy as np              # pip install numpy
from   settings import Settings
from   core_functions import *




settings   = Settings( )
fmap_file  = f"{results_path}forward_map.csv"
debug_file = f"{results_path}debug.png"
debug = False                   # show debugging information and create debugging files
photo_with_dots = None          # filename of image with dots
photo_without_dots = None       # filename of image without dots
threshold_step = 8              # threshold stepping value




def main( ):
    global settings

    print( "" )
    create_results_directory( )
    process_commandline( )

    while settings.dot.threshold_used < 256:
        points = find_calibration_points( )
        if points is not None:
            break
        if settings.dot.threshold_used == 256-threshold_step:
            settings.dot.threshold_used = 255-threshold_step
        settings.dot.threshold_used += threshold_step
    if points is None:
        print( "FATAL - cannot find expected number of calibration points!" )
        exit( )

    photocoords = sequence_calibration_points( points )
    print( f" Number of photo dots = {len(photocoords)}\n" )

    if debug:
        debug_calibration_points( photocoords, debug_file, True )

    isOk = validate_photo_coords( photocoords )
    if isOk is False:
        print( "FATAL - Photo dots sequencing FAILED!" )
        exit( )

    incoords  = create_calibration_dot_coordinates( settings, "input", False )
    outcoords = create_calibration_dot_coordinates( settings, "output", True )
    get_calibration_scaling( incoords, photocoords )
    incoords = calculate_input_coordinates( incoords, photocoords )
    save_forward_map_csv( incoords, outcoords, fmap_file, True )    # IMPORTANT NOTE: photocoords (kinda) is used as the source, and outcoords is used as the target, which solves the invert.
    print( f" Horz scale of {settings.dot.xscale_used} was used" )
    print( f" Vert scale of {settings.dot.yscale_used} was used" )

    settings.save( )




def process_commandline( ):
    global debug
    global photo_with_dots
    global photo_without_dots

    args = iter( sys.argv[1:] )
    arg  = next( args, None )
    show_help = False

    while arg is not None:
        if arg=="photo" or arg=="file":
            photo_with_dots = photo_without_dots = None
            arg = next( args, None )
            if arg is None:
                break
        if os.path.isfile(arg) is True:
            if photo_with_dots is None:
                photo_with_dots = arg
            elif photo_without_dots is None:
                photo_without_dots = arg
            arg = next( args, None )
            continue

        if arg=="-h" or arg=="--help" or arg=="?" or arg=="-?":
            show_help = True
        elif arg=="-d" or arg=="--debug":
            debug = True
        else:
            print( f"Invalid option: {arg}" )

        arg = next( args, None )

    # Validate parameters
    if show_help or photo_with_dots==None:
        exit( f"Usage: {sys.argv[0]} <withdots> [<nodots>] [--debug]" )
    elif os.path.isfile(photo_with_dots) is False:
        exit( f"ERROR: Image photo file '{photo_with_dots}' does not exist!" )
    elif cv2.haveImageReader(photo_with_dots) is False:
        exit( f"ERROR: File '{photo_with_dots}' is not a valid image photo!" )

    if photo_without_dots is not None and cv2.haveImageReader(photo_without_dots) is False:
        exit( f"ERROR: File '{photo_without_dots}' is not a valid image photo!" )




def find_calibration_points( ) -> list:
    nTotalPoints = settings.dot.cols * settings.dot.rows

    print( f" Processing file {photo_with_dots} with threshold {settings.dot.threshold_used}" )

    # load calibration image
    imcal = get_calibration_image( photo_with_dots, photo_without_dots )

    # setup dot detector parameters
    params = cv2.SimpleBlobDetector_Params( )
    params.filterByColor = True
    params.blobColor = 255        # find white dots against black background
    params.filterByArea = True    # Set to True if image may have small noise blobs >= minThreshold
    params.minArea = 9            # Ignore small blobs (9 ~= 3x3 dot)
    params.filterByCircularity = False
    params.filterByConvexity = False
    params.filterByInertia = False
    params.thresholdStep = threshold_step
    params.minThreshold = settings.dot.threshold_used
    params.maxThreshold = 255
    params.minRepeatability = 2
    params.minDistBetweenBlobs = 20
    det = cv2.SimpleBlobDetector_create( params )

    # detect dots as key points
    keypoints = det.detect( imcal )

    # convert keypoints to list of point tuples
    points = list( tuple(kp.pt for kp in keypoints) )

    # test number of points found vs expected number of points
    if len(points) != nTotalPoints:
        print( f" Number of points ({len(points)}) is not expected value ({nTotalPoints})." )
        return None

    return points




def sequence_calibration_points( points:list ) -> list:
    nTotalPoints = settings.dot.cols * settings.dot.rows

    # create an empty photo coords list of tuples of nTotalPoints size
    photocoords = [()] * nTotalPoints

    # loop for each column of dots within points list
    for x in range(settings.dot.cols):
        # find top/left and bottom/right dots in points list
        topleft = sorted( points, key=lambda pt: (pt[0]) + (pt[1]) )[0]          # tl = min(x+y)
        botleft = sorted( points, key=lambda pt: (pt[0]) - (pt[1]) )[0]          # bl = min(x-y)
  
        # find the nearest dot row to the top/left - bottom/right line segment based on perpendicular distance
        dotcol = sorted( points, key=lambda pt: dist_to_line(pt,topleft,botleft) )[:settings.dot.rows]

        # sort the nearest dot row in ascending Y order (top to bottom)
        dotcol = sorted( dotcol, key=lambda pt: pt[1] )

        # for each dot in this column of dots...
        for y,dot in enumerate(dotcol):
            # transpose this dot coordinate into the photo coords list
            photocoords[y*settings.dot.cols+x] = dot
            # remove this dot from the points list
            points.remove( dot )

    return photocoords




def validate_photo_coords( photocoords:list ) -> bool:
    nTotalPoints = settings.dot.cols * settings.dot.rows
    isOk = True

    # validate all coords
    for d in range(nTotalPoints-1):
        col = d % settings.dot.cols
        x1,y1 = photocoords[d]
        x2,y2 = photocoords[d+1]

        if col == 0:                  # first column
            ldx = x2 - x1
            if d < settings.dot.cols: ldy = abs( photocoords[d+settings.dot.cols][1] - y1 )
            else:                     ldy = abs( y1 - photocoords[d-settings.dot.cols][1] )

        dx = x2 - x1
        dy = abs( y2 - y1 )
        if col < settings.dot.cols-1:             # not last retrace column
            if dx>0 and dx>=ldx/2 and dx<=ldx*1.5 and dy<=ldy/2:
                ldx = dx
            else:
                isOk = False
        else:
            if dx < 0:
                ldx = dx
            else:
                isOk = False

    return isOk




def get_calibration_scaling( incoords:list, photocoords:list ) -> tuple:
    global settings

    icenter = settings.dot.rows//2*settings.dot.cols + settings.dot.cols//2
    ixbefore,ixafter = icenter-1, icenter+1
    iybefore,iyafter = icenter-settings.dot.cols, icenter+settings.dot.cols

    if settings.dot.xscale_used == 0:
        settings.dot.xscale_used = (incoords[ixafter][0]-incoords[ixbefore][0]) / (photocoords[ixafter][0]-photocoords[ixbefore][0])
    if settings.dot.yscale_used == 0:
        settings.dot.yscale_used = (incoords[iyafter][1]-incoords[iybefore][1]) / (photocoords[iyafter][1]-photocoords[iybefore][1])




def calculate_input_coordinates( incoords:list, photocoords:list ) -> list:
    nTotalPoints = settings.dot.cols * settings.dot.rows

    icenter = settings.dot.rows//2*settings.dot.cols + settings.dot.cols//2
    xadj = incoords[icenter][0] - (photocoords[icenter][0]*settings.dot.xscale_used)
    yadj = incoords[icenter][1] - (photocoords[icenter][1]*settings.dot.yscale_used)

    newcoords = [()] * nTotalPoints

    for i,s in enumerate(photocoords):
        xout = (s[0]*settings.dot.xscale_used) + xadj
        yout = (s[1]*settings.dot.yscale_used) + yadj
        newcoords[i] = ( xout, yout )

    return newcoords




def get_calibration_image( photo_with_dots:str, photo_without_dots:str ) -> np.ndarray:
    if photo_with_dots is None:
        return None

    imcal = cv2.imread( photo_with_dots )
    if photo_without_dots is not None:
        imsub = cv2.imread( photo_without_dots )
        imcal = cv2.absdiff( imcal, imsub )

    return imcal




def debug_calibration_points( photocoords:list, debug_filename:str, verbose:bool=False ):
    halfdot = settings.dot.size // 2
    nTotalPoints = settings.dot.cols * settings.dot.rows
    baseName,_ = os.path.splitext( photo_with_dots )

    # load calibration image
    imcal = get_calibration_image( photo_with_dots, photo_without_dots )

    # draw dots in image photo
    for d in range(nTotalPoints):
        col = d % settings.dot.cols
        x1,y1 = photocoords[d]

        px1, py1 = int(x1+0.5), int(y1+0.5)
        cv2.rectangle( imcal, (px1-halfdot,py1-halfdot), (px1+halfdot,py1+halfdot), (255,0,0), -1 )

        if d < nTotalPoints-1:              # everything but the last dot (draw lines)
            x2,y2 = photocoords[d+1]
            color = (0,128,0)               # default line color

            if col == 0:                    # first column
                ldx = x2 - x1
                if d < settings.dot.cols: ldy = abs( photocoords[d+settings.dot.cols][1] - y1 )
                else:                     ldy = abs( y1 - photocoords[d-settings.dot.cols][1] )

            dx = x2 - x1
            dy = abs( y2 - y1 )
            if col < settings.dot.cols-1:               # not last retrace column
                if dx>0 and dx>=ldx/2 and dx<=ldx*1.5 and dy<=ldy/2:
                    ldx = dx
                else:
                    color = (0,0,255)       # error line color
            else:

                if dx < 0:
                    ldx = dx
                    color = (96,0,0)        # retrace line color
                else:
                    color = (0,0,255)       # error line color

            px2, py2 = int(x2+0.5), int(y2+0.5)
            cv2.line( imcal, (px1,py1), (px2,py2), color, 1 )
                  
        cv2.rectangle( imcal, (px1,py1), (px1,py1), (0,255,0), -1 )
        cv2.putText( imcal, f"{d}", (px1-8,py1+36), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0,255,0), 2 )

    # update image photo with debugging overlays
    cv2.imwrite( debug_filename, imcal )
    if verbose:
        print( f" Created debug image in {debug_filename}" )




def dist_to_line( pt, p1, p2 ):
    pt = np.array( pt )
    p1 = np.array( p1 )
    p2 = np.array( p2 )
    
    #adjust to 3d vector
    pt_3d = np.append( pt, 0 )
    p1_3d = np.append( p1, 0 )
    p2_3d = np.append( p2, 0 )
    
    cross = np.cross(p2_3d-p1_3d,pt_3d-p1_3d)
    dist = np.abs( cross[2] / np.linalg.norm(p2_3d-p1_3d) )
    return dist




if __name__ == "__main__":
    main( )



