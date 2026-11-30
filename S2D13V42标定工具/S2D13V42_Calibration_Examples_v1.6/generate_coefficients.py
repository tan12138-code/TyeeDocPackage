'''
generate_coefficients.py
(C)SEIKO EPSON CORPORATION 2023,2025. All rights reserved.
'''




import sys
import os
import numpy as np              # pip install numpy
from   core_functions import *



#default forward map file generated from earlier step
forward_map_file = f"{results_path}forward_map.csv"

#4th order polynomial output files
coeff_file_4thorder       = f"{results_path}coefficients_4thOrder.csv"
coeff_reg_file_4thorder   = f"{results_path}coefficients_reg_values_4thOrder.csv"
math_file_4thorder        = f"{results_path}coefficients_math_4thOrder.txt"

#3rd order polynomial output files
coeff_file_3rdorder       = f"{results_path}coefficients_3rdOrder.csv"
coeff_reg_file_3rdorder   = f"{results_path}coefficients_reg_values_3rdOrder.csv"
math_file_3rdorder        = f"{results_path}coefficients_math_3rdOrder.txt"

#2nd order polynomial output files
coeff_file_2ndorder       = f"{results_path}coefficients_2ndOrder.csv"
coeff_reg_file_2ndorder   = f"{results_path}coefficients_reg_values_2ndOrder.csv"
math_file_2ndorder        = f"{results_path}coefficients_math_2ndOrder.txt"
  



def main( ):
    print( "" )
    create_results_directory( )
    process_commandline( )

    source,target = load_forward_map_csv( forward_map_file, True )
    
    #process 4th order
    print( "2. Calculating coefficients using 4th order polynomials..." )
    A,B = calculate_coefficients( 4, source, target, math_file_4thorder )
    error_check_coefficient( 4, A, B ) #error/value check that the coefficient is in the allowable range
    save_coefficients_csv( A, B, coeff_file_4thorder, coeff_reg_file_4thorder, verbose=True )
    print( "   Done.\n\n" )

    #process 3rd order
    print( "3. Calculating coefficients using 3rd order polynomials..." )
    A,B = calculate_coefficients( 3, source, target, math_file_3rdorder )
    error_check_coefficient( 3, A, B ) #error/value check that the coefficient is in the allowable range
    save_coefficients_csv( A, B, coeff_file_3rdorder, coeff_reg_file_3rdorder, verbose=True )
    print( "   Done.\n\n" )

    #process 2nd order
    print( "4. Calculating coefficients using 2nd order polynomials..." )
    A,B = calculate_coefficients( 2, source, target, math_file_2ndorder )
    error_check_coefficient( 2, A, B ) #error/value check that the coefficient is in the allowable range
    save_coefficients_csv( A, B, coeff_file_2ndorder, coeff_reg_file_2ndorder, verbose=True )
    print( "   Done.\n\n" )
    
    
def process_commandline( ):
    global forward_map_file
    
    args = iter( sys.argv[1:] )
    arg  = next( args, None )

    while arg is not None:
        if arg=="-h" or arg=="--help" or arg=="?" or arg=="-?":
            exit( f"Usage: {sys.argv[0]} <polynomial order> <fmap>" )
        elif os.path.isfile(arg) is True:
            forward_map_file = arg
        else:
            exit( f"ERROR: {arg} is not a file!" )
        arg = next( args, None )

    # Validate parameters
    if os.path.isfile(forward_map_file) is False:
        exit( f"ERROR: Forward map file '{forward_map_file}' does not exist!" )




if __name__ == "__main__":
    main( )



