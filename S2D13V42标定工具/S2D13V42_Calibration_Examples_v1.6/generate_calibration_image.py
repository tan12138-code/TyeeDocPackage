'''
generate_calibration_image.py
(C)SEIKO EPSON CORPORATION 2023,2025. All rights reserved.
'''




from settings import Settings
from core_functions import *




settings = Settings( )




def main( ):
    print( "" )
    create_results_directory( )

    # Generate calibration image.
    print( f" Creating {settings.input.width}x{settings.input.height} calibration image of {settings.dot.cols}x{settings.dot.rows} dots (with dot size of {settings.dot.size})." )

    # Create image with dots.
    incoords  = create_calibration_dot_coordinates( settings, "input", True )
    image = create_calibration_image( settings.input.width, settings.input.height, settings.dot.cols, settings.dot.rows, settings.dot.size, incoords )
    save_image( image, f"{results_path}cal{settings.input.width}x{settings.input.height}_dots{settings.dot.cols}x{settings.dot.rows}x{settings.dot.size}.png", True )

    # Create image without dots.
    image = create_blank_image( settings.input.width, settings.input.height )
    save_image( image, f"{results_path}cal{settings.input.width}x{settings.input.height}_nodots.png", True )

    # Create coefficients to use with these images.
    print( f"\n Please use these coefficients when showing both images:" )
    coeff_file     = f"{results_path}cal{settings.input.width}x{settings.input.height}_coefficients.csv"
    coeff_reg_file = f"{results_path}cal{settings.input.width}x{settings.input.height}_coefficients_reg_values.csv"
    math_file      = f"{results_path}cal{settings.input.width}x{settings.input.height}_math.txt"
    incoords  = create_calibration_dot_coordinates( settings, "input", False )
    outcoords = create_calibration_dot_coordinates( settings, "output", True )
    A,B = calculate_coefficients( 4, incoords, outcoords, math_file )       #4 = 4th order polynomials
    save_coefficients_csv( A, B, coeff_file, coeff_reg_file, verbose=True )
    save_forward_map_csv( incoords, outcoords, f"{results_path}cal{settings.input.width}x{settings.input.height}_forward_map.csv", True )

    settings.save( )




if __name__ == "__main__":
    main( )



