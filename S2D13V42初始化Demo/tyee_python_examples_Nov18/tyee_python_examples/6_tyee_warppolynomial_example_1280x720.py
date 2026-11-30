"""
Tyee Warp Polynomial Example
Python script for Rpi that demonstrates how to program Warp Polynomials to 
enable Display Warping using the S2D13V42 (Tyee) ECC evaluation board.

Uses:   - Double Buffering
        - Polynomial CRC is enabled


(C)SEIKO EPSON CORPORATION 2022. All rights reserved.
---------------------------------------------------------------
 Requires:    - Rpi 3+ or 4
              - SenseHat sensor board
              - S2D13V42 (Tyee) ECC eval board
              - HDMI display capable of displaying the target resolution
              - Total Phase Aardvark SPI Adapter
 demonstrates - Warp Polynomials  
---------------------------------------------------------------
"""

from time import sleep
from sense_hat import SenseHat
import numpy as np
import array
from PIL import Image   #needed for framebuffer image handling

from tyee import TyeeClass
from device_regs import *


# CONFIGURATION VARIABLES
# DISP_WIDTH and DISP_HEIGHT must match the RPi display configuration as set in /boot/config.txt
DISP_WIDTH = 1280
DISP_HEIGHT = 720
DISP_LAYERS = 3     # R, G, B

# Tyee configuration file in .CSV format
CFG_FILE = "/home/pi/tyeesample/tyee_sample_settings_basic_1280x720.csv"

#images to be displayed
BG_IMAGE = "/home/pi/tyeesample/images/bg_sample_1280x720.jpg"
#BG_IMAGE = "/home/pi/tyeesample/images/warp_sample2_1280x720.jpg"


# Constants for use with Sense HAT functions.
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GRN = (0, 255, 0)
BLU = (0, 0, 255)


#initialization
#----------------------
def init_platform(tyee=None, sense=None) -> None:
    """
    In this sample, hardware initialization consists of the following steps:
    - Prepare the Rpi Sense HAT for use
    - display Revision/Product code to confirm SPI communications
    - Configure the Tyee according a predetermined configuration
    :return: None
    """

    # Prepare the Rpi Sense HAT for use.
    sense.clear(WHITE)
    sense.show_letter("W", text_colour=BLU)

    # Display rev-code and prod-code
    rcode = tyee.read(REG000_RevCode_Reg)
    pcode = tyee.read(REG002_ProdCode_Reg)
    print(f"\tTyee product code: 0x{pcode:04X}     revision code: 0x{rcode:04X}")

    # Configure the Tyee according a predetermined configuration.
    tyee.load_csv(CFG_FILE)
    
    #change invalid color to blue so warping is more evident
    tyee.write_crc(REG4000_MWarpInvalidColor0_Reg, 0x00FF)      #high byte: green, low byte: blue
    tyee.write_crc(REG4002_MWarpInvalidColor1_Reg, 0x0000)      #low byte is red
    

#load the images
#----------------------
def do_loadimages(tyee=None, sense=None):
    """
    loads the images for the example
    :param tyee: TyeeClass object for accessing the S2D13V42 (Tyee)
    :param sense: RPi Sense HAT object for accessing the Sense HAT 
    :return:
    """

    #setup the fb geometry
    w = DISP_WIDTH
    h = DISP_HEIGHT
    c = DISP_LAYERS

    #map the fb
    fb = np.memmap('/dev/fb0', dtype='uint8', mode='w+', shape=(h,w,c))
    
    #open the images
    bgim = Image.open(BG_IMAGE)

    #now prep the image to display
    n = np.array(bgim)
    n = n[:,:,::-1]
    fb[:] = n
    
    #close the images
    bgim.close()


#load the warp coefficients
#----------------------
def writeWarpCoef( Val , tyee=None, SelAB='A' , n=0, Buf= 0 ):
    #calculates which address to write 
    #calculate distance between buffer 1 and 0
    buffer_offset = {
    0   : 0,
    1   : REG6000_PolyCoefBuf1A0_15_00_Reg - REG5004_PolyCoefBuf0A0_15_00_Reg
    }
    #calculate difference between B and A
    AB_offset ={
    'A' :  0 ,
    'B' : REG5040_PolyCoefBuf0B0_15_00_Reg - REG5004_PolyCoefBuf0A0_15_00_Reg
    }
    #Now calculate the Address to write to
    Base = REG5004_PolyCoefBuf0A0_15_00_Reg + buffer_offset[Buf] + AB_offset[SelAB] + 4*n
    tyee.write_crc(Base     ,  Val     )
    regval = tyee.read(Base)
    print("Warp: REG[%04X] = %04X" %(Base,regval))
    tyee.write_crc(Base + 2 , (Val>>16))
    regval = tyee.read(Base+2)
    print("Warp: REG[%04X] = %04X" %(Base+2,regval))


#load the warp coefficients
#----------------------
def writeWarpCoefFile( filename, tyee=None, buf=None ):
    ##Reads in Warping coefficients from file writes into polycoef registers
    coef = []
    
    #open read all lines from file store in coef list
    file = open(filename,"r")
    for line in file.readlines(): 
      coef.append(int(line)) 
    file.close()
    
    #check if buf was specified if not chose unselected buffer
    if(buf == None):
      if(tyee.read(REG5002_PolyCoefBufStatus_Reg)):
        buf = 0
      else:
        buf = 1
        
    #write coefficients to registers
    for index in range(30):
        selAB = "A" if(index<15) else "B"
        writeWarpCoef( coef[index], tyee, SelAB = selAB, n = index%15, Buf = buf )


def do_warping(tyee=None, sense=None):
    """
    Performs Display Warping using Polynomials
    :param tyee: TyeeClass object for accessing the S2D13V42 (Tyee)
    :param sense: RPi Sense HAT object for accessing the Sense HAT 
    :return:
    """

    #buffer selection values
    BUF0 = 0xD9A5
    BUF1 = 0x6E5B

    #select Buffer 0 to start
    tyee.write_crc(REG5000_PolyCoefBufSel_Reg, BUF0)
    curr_tbuff = 0

    #make sure Warp Polynomial CRC Check is disabled
    tyee.write_crc(REGB002_WarpPolyCrcEn_Reg, 0x0000)

    #configure the polynomial values in buffers 0 and 1
    #-buffer 0 is set to no warp
    writeWarpCoefFile( r"/home/pi/tyeesample/warp_coefficients_nowarp_1280x720.txt" , tyee, buf=0,  )

    #-buffer 1 is set to perform warp
    writeWarpCoefFile( r"/home/pi/tyeesample/warp_coefficients_1280x720.txt" , tyee, buf=1 )

    #set the CRC expected value registers for buffer #0 and buffer #1
    tyee.write_crc(REGB004_WarpExpectedPolyBuf0Crc0_Reg, 0xE3F0)
    tyee.write_crc(REGB006_WarpExpectedPolyBuf0Crc1_Reg, 0xA35C)
    tyee.write_crc(REGB008_WarpExpectedPolyBuf1Crc0_Reg, 0x1E9B)
    tyee.write_crc(REGB00A_WarpExpectedPolyBuf1Crc1_Reg, 0x3A8E)

    #clear the Polynomial Coefficient CRC Error Status
    tyee.write_crc(REG9008_IntIRQ0RawStatus1_Reg, 0x0010)

    #enable Warp Polynomial CRC Check
    tyee.write_crc(REGB002_WarpPolyCrcEn_Reg, 0x0001)
    
    #do initial check for a CRC error
    regval = tyee.read(REG9008_IntIRQ0RawStatus1_Reg)
    if (regval & 0x0010):
        print("\t\tREG[9008] = %04X,  CRC Error occurred" %regval)
    else:
        print("\t\tREG[9008] = %04X,  No CRC Error" %regval)
    
    #setup variables for the loop
    isLoop = True
    numcycles = 0       #number of cycles that have been done
    maxcycles = 10       #number of cycles to do before ending the loop
    
    #start the loop and run while numcycles < maxcycles
    while isLoop:
        # -1: select the other buffer
        # -2: wait for the status to indicate the other buffer is selected
        if (curr_tbuff == 0):
            #-1: switch to buffer 1
            tyee.write_crc(REG5000_PolyCoefBufSel_Reg, BUF1)
            #-2: wait for the status to indicate the updated buffer is selected
            while (curr_tbuff == tyee.read(REG5002_PolyCoefBufStatus_Reg)):
                pass
            curr_tbuff = 1
        else:
            #-1: switch to buffer 0
            tyee.write_crc(REG5000_PolyCoefBufSel_Reg, BUF0)
            #-2: wait for the status to indicate the updated buffer is selected
            while (curr_tbuff == tyee.read(REG5002_PolyCoefBufStatus_Reg)):
                pass
            curr_tbuff = 0

        #wait for buffer to be updated and visible
        sleep(2)
        
        #increment cycle counter
        numcycles = numcycles+1
        print("\t\tWarp Cycle: %d" %numcycles)
        
        #check for a CRC error
        regval = tyee.read(REG9008_IntIRQ0RawStatus1_Reg)
        if (regval & 0x0010):
            print("\t\tREG[9008] = %04X,  CRC Error occurred" %regval)
        else:
            print("\t\tREG[9008] = %04X,  No CRC Error" %regval)

        #stop the loop once numcycles < maxcycles
        if numcycles >= maxcycles:
            isLoop = False

        #uncomment to see calculated value
        # regval1 = tyee.read(REGB00C_WarpPolyCalcCrc0_Reg)
        # regval2 = tyee.read(REGB00E_WarpPolyCalcCrc1_Reg)
        # print("\t\tCRC Calculated Value = %04X %04X" %(regval2,regval1))

    #switch to buffer 0 for default view, if necessary
    if (curr_tbuff == 1):
        #-1: switch to buffer 1
        tyee.write_crc(REG5000_PolyCoefBufSel_Reg, BUF0)
        #-2: wait for the status to indicate the updated buffer is selected
        while (1 == tyee.read(REG5002_PolyCoefBufStatus_Reg)):
            pass
        curr_tbuff = 0


def main():
    """
    This is the routine the sample code is run from.
    In general, it's better practice to not run from __main__
    :return: None
    """
    tyee = TyeeClass()
    sense = SenseHat()

    print("Starting Warp Polynomial example...")

    #initialize Tyee
    print("\tInitializing Tyee...")
    init_platform(tyee=tyee, sense=sense)
    
    #load the image
    print("\tLoading image...")
    do_loadimages(tyee=tyee, sense=sense)
    sleep(3)

    #perform Display Warping using Polynomials with Double Buffering
    print("\tEntering Warp Polynomial Loop")
    do_warping(tyee=tyee, sense=sense)

    print("...Warp Polynomial  example complete")
    sense.clear(BLACK)


if __name__ == "__main__":
    main()
