"""
Tyee Local Transform Example
Python script for Rpi that demonstrates how to perform local transforms using
the S2D13V42 (Tyee) ECC evaluation board.

Uses:   - Double Buffering
        - Local Transform CRC is enabled
        - Non-AR Regions


(C)SEIKO EPSON CORPORATION 2022. All rights reserved.
---------------------------------------------------------------
 Requires:    - Rpi 3+ or 4
              - SenseHat sensor board
              - S2D13V42 (Tyee) ECC eval board
              - HDMI display capable of displaying the target resolution
              - Total Phase Aardvark SPI Adapter
 demonstrates - Local Transform  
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


# Constants for use with Sense HAT functions.
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GRN = (0, 255, 0)
BLU = (0, 0, 255)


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
    sense.show_letter("G", text_colour=BLU)

    # Display rev-code and prod-code
    rcode = tyee.read(REG000_RevCode_Reg)
    pcode = tyee.read(REG002_ProdCode_Reg)
    print(f"\tTyee product code: 0x{pcode:04X}     revision code: 0x{rcode:04X}")

    # Configure the Tyee according a predetermined configuration.
    tyee.load_csv(CFG_FILE)

    #setup Non-AR regions
    tyee.write_crc(REG4008_NonAR_0_XStart_Reg, 0x0208)
    tyee.write_crc(REG400A_NonAR_0_Ystart_Reg, 0x0166)
    tyee.write_crc(REG400C_NonAR_0_Width_Reg, 0x00CC)
    tyee.write_crc(REG400E_NonAR_0_Height_Reg, 0x0220)
    tyee.write_crc(REG4010_NonAR_1_XStart_Reg, 0x0000)
    tyee.write_crc(REG4012_NonAR_1_Ystart_Reg, 0x0000)
    tyee.write_crc(REG4014_NonAR_1_Width_Reg, 0x0000)
    tyee.write_crc(REG4016_NonAR_1_Height_Reg, 0x0000)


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


def do_rotation(tyee=None, sense=None):
    """
    Performs a rotation using Local Transform
    :param tyee: TyeeClass object for accessing the S2D13V42 (Tyee)
    :param sense: RPi Sense HAT object for accessing the Sense HAT 
    :return:
    """

    #select Buffer 0 to start
    tyee.write_crc(REG8000_WarpLatCompCoefBufSel_Reg, 0xD9A5)
    curr_tbuff = 0

    #make sure Local Transform CRC Check is disabled
    tyee.write_crc(REG8028_WarpLatCompCoefCRCEn_Reg, 0x0000)

    #configure the values for local transform buffers 0 and 1 for a rotation
    #-buffer 0 is set to no rotation
    tyee.write_crc(REG8004_WarpLatCompCoefbuf0_a11_15_00_Reg, 0x8000)
    tyee.write_crc(REG8006_WarpLatCompCoefbuf0_a11_16_16_Reg, 0x0000)
    tyee.write_crc(REG8008_WarpLatCompCoefbuf0_a12_15_00_Reg, 0x0000)
    tyee.write_crc(REG800A_WarpLatCompCoefbuf0_a13_15_00_Reg, 0x0000)
    tyee.write_crc(REG800C_WarpLatCompCoefbuf0_a21_15_00_Reg, 0x0000)
    tyee.write_crc(REG800E_WarpLatCompCoefbuf0_a22_15_00_Reg, 0x8000)
    tyee.write_crc(REG8010_WarpLatCompCoefbuf0_a22_16_16_Reg, 0x0000)
    tyee.write_crc(REG8012_WarpLatCompCoefbuf0_a23_15_00_Reg, 0x0000)

    #-buffer 1 is set to show rotation
    tyee.write_crc(REG8014_WarpLatCompCoefbuf1_a11_15_00_Reg, 0x7FD3)
    tyee.write_crc(REG8016_WarpLatCompCoefbuf1_a11_16_16_Reg, 0x0000)
    tyee.write_crc(REG8018_WarpLatCompCoefbuf1_a12_15_00_Reg, 0xF94D)
    tyee.write_crc(REG801A_WarpLatCompCoefbuf1_a13_15_00_Reg, 0x00DA)
    tyee.write_crc(REG801C_WarpLatCompCoefbuf1_a21_15_00_Reg, 0x06B3)
    tyee.write_crc(REG801E_WarpLatCompCoefbuf1_a22_15_00_Reg, 0x7FD3)
    tyee.write_crc(REG8020_WarpLatCompCoefbuf1_a22_16_16_Reg, 0x0000)
    tyee.write_crc(REG8022_WarpLatCompCoefbuf1_a23_15_00_Reg, 0xFEAE)

    #set the CRC expected value registers
    tyee.write_crc(REG802A_WarpLatCompCoefbuf0CRC_Reg, 0x7E8D)
    tyee.write_crc(REG802C_WarpLatCompCoefbuf1CRC_Reg, 0xDD66)

    #clear the Local Transform CRC Error Status
    tyee.write_crc(REG9008_IntIRQ0RawStatus1_Reg, 0x0020)

    #enable Local Transform CRC Check
    tyee.write_crc(REG8028_WarpLatCompCoefCRCEn_Reg, 0x0001)
    
    #do initial check for a CRC error
    regval = tyee.read(REG9008_IntIRQ0RawStatus1_Reg)
    if (regval & 0x0020):
        print("\t\tREG[9008] = %04X,  CRC Error occurred" %regval)
    else:
        print("\t\tREG[9008] = %04X,  No CRC Error" %regval)
    
    #setup variables for the loop
    isLoop = True
    numcycles = 0       #number of cycles that have been done
    maxcycles = 5       #number of cycles to do before ending the loop
    
    #start the loop and run while numcycles < maxcycles
    while isLoop:
        # -1: select the other buffer
        # -2: wait for the status to indicate the other buffer is selected
        if (curr_tbuff == 0):
            #-1: switch to buffer 1
            tyee.write_crc(REG8000_WarpLatCompCoefBufSel_Reg, 0x6E5B)
            #-2: wait for the status to indicate the updated buffer is selected
            while (curr_tbuff == tyee.read(REG8002_WarpLatCompCoefBufStatus_Reg)):
                pass
            curr_tbuff = 1
        else:
            #-1: switch to buffer 0
            tyee.write_crc(REG8000_WarpLatCompCoefBufSel_Reg, 0xD9A5)
            #-2: wait for the status to indicate the updated buffer is selected
            while (curr_tbuff == tyee.read(REG8002_WarpLatCompCoefBufStatus_Reg)):
                pass
            curr_tbuff = 0

        #wait for a second for buffer to be updated and visible
        sleep(2)
        #increment cycle counter
        numcycles = numcycles+1
        print("\t\tRotation Cycle: %d" %numcycles)
        
        #check for a CRC error
        regval = tyee.read(REG9008_IntIRQ0RawStatus1_Reg)
        if (regval & 0x0020):
            print("\t\tREG[9008] = %04X,  CRC Error occurred" %regval)
        else:
            print("\t\tREG[9008] = %04X,  No CRC Error" %regval)

        #stop the loop once numcycles < maxcycles
        if numcycles >= maxcycles:
            isLoop = False

        #check calculated value
        #regval = tyee.read(REG802E_WarpLatCompCoefCalcCRC_Reg)
        #print("CRC Calc Value = %04X" %regval)    

    #switch to buffer 0 for default view, if necessary
    if (curr_tbuff == 1):
        #-1: switch to buffer 1
        tyee.write_crc(REG8000_WarpLatCompCoefBufSel_Reg, 0xD9A5)
        #-2: wait for the status to indicate the updated buffer is selected
        while (1 == tyee.read(REG8002_WarpLatCompCoefBufStatus_Reg)):
            pass
        curr_tbuff = 0


def do_scaling(tyee=None, sense=None):
    """
    Performs scaling using Local Transform
    :param tyee: TyeeClass object for accessing the S2D13V42 (Tyee)
    :param sense: RPi Sense HAT object for accessing the Sense HAT 
    :return:
    """

    #select Buffer 0 to start
    tyee.write_crc(REG8000_WarpLatCompCoefBufSel_Reg, 0xD9A5)
    curr_tbuff = 0

    #make sure Local Transform CRC Check is disabled
    tyee.write_crc(REG8028_WarpLatCompCoefCRCEn_Reg, 0x0000)

    #configure the values for local transform buffers 0 and 1
    #-buffer 0 is set to no scaling
    tyee.write_crc(REG8004_WarpLatCompCoefbuf0_a11_15_00_Reg, 0x8000)
    tyee.write_crc(REG8006_WarpLatCompCoefbuf0_a11_16_16_Reg, 0x0000)
    tyee.write_crc(REG8008_WarpLatCompCoefbuf0_a12_15_00_Reg, 0x0000)
    tyee.write_crc(REG800A_WarpLatCompCoefbuf0_a13_15_00_Reg, 0x0000)
    tyee.write_crc(REG800C_WarpLatCompCoefbuf0_a21_15_00_Reg, 0x0000)
    tyee.write_crc(REG800E_WarpLatCompCoefbuf0_a22_15_00_Reg, 0x8000)
    tyee.write_crc(REG8010_WarpLatCompCoefbuf0_a22_16_16_Reg, 0x0000)
    tyee.write_crc(REG8012_WarpLatCompCoefbuf0_a23_15_00_Reg, 0x0000)
    
    #-buffer 1 is set to show scaling
    tyee.write_crc(REG8014_WarpLatCompCoefbuf1_a11_15_00_Reg, 0xA000)
    tyee.write_crc(REG8016_WarpLatCompCoefbuf1_a11_16_16_Reg, 0x0000)
    tyee.write_crc(REG8018_WarpLatCompCoefbuf1_a12_15_00_Reg, 0x0000)
    tyee.write_crc(REG801A_WarpLatCompCoefbuf1_a13_15_00_Reg, 0xF998)
    tyee.write_crc(REG801C_WarpLatCompCoefbuf1_a21_15_00_Reg, 0x0000)
    tyee.write_crc(REG801E_WarpLatCompCoefbuf1_a22_15_00_Reg, 0xA000)
    tyee.write_crc(REG8020_WarpLatCompCoefbuf1_a22_16_16_Reg, 0x0000)
    tyee.write_crc(REG8022_WarpLatCompCoefbuf1_a23_15_00_Reg, 0xFC18)

    #set the CRC expected value registers
    tyee.write_crc(REG802A_WarpLatCompCoefbuf0CRC_Reg, 0x7E8D)
    tyee.write_crc(REG802C_WarpLatCompCoefbuf1CRC_Reg, 0xBF8B)

    #clear the Local Transform CRC Error Status
    tyee.write_crc(REG9008_IntIRQ0RawStatus1_Reg, 0x0020)

    #enable Local Transform CRC Check
    tyee.write_crc(REG8028_WarpLatCompCoefCRCEn_Reg, 0x0001)
    
    #initial check for a CRC error
    regval = tyee.read(REG9008_IntIRQ0RawStatus1_Reg)
    if (regval & 0x0020):
        print("\t\tREG[9008] = %04X,  CRC Error occurred" %regval)
    else:
        print("\t\tREG[9008] = %04X,  No CRC Error" %regval)

    #setup variables for the loop
    isLoop = True
    numcycles = 0       #number of cycles that have been done
    maxcycles = 5      #number of cycles to do before ending the loop
    
    #start the loop and run while numcycles < maxcycles
    while isLoop:
        # -1: select the other buffer
        # -2: wait for the status to indicate the other buffer is selected
        if (curr_tbuff == 0):
            #-1: switch to buffer 1
            tyee.write_crc(REG8000_WarpLatCompCoefBufSel_Reg, 0x6E5B)
            #-2: wait for the status to indicate the updated buffer is selected
            while (curr_tbuff == tyee.read(REG8002_WarpLatCompCoefBufStatus_Reg)):
                pass
            curr_tbuff = 1
        else:
            #-1: switch to buffer 0
            tyee.write_crc(REG8000_WarpLatCompCoefBufSel_Reg, 0xD9A5)
            #-2: wait for the status to indicate the updated buffer is selected
            while (curr_tbuff == tyee.read(REG8002_WarpLatCompCoefBufStatus_Reg)):
                pass
            curr_tbuff = 0
            

        #wait for a second for buffer to be updated and visible
        sleep(2)
        #increment cycle counter
        numcycles = numcycles+1
        print("\t\tScaling Cycle: %d" %numcycles)

        #check for a CRC error
        regval = tyee.read(REG9008_IntIRQ0RawStatus1_Reg)
        if (regval & 0x0020):
            print("\t\tREG[9008] = %04X,  CRC Error occurred" %regval)
        else:
            print("\t\tREG[9008] = %04X,  No CRC Error" %regval)

        #check calculated value
        #regval = tyee.read(REG802E_WarpLatCompCoefCalcCRC_Reg)
        #print("CRC Calc Value = %04X" %regval)
        

        #stop the loop once numcycles < maxcycles
        if numcycles >= maxcycles:
            isLoop = False

    #switch to buffer 0 for default view, if necessary
    if (curr_tbuff == 1):
        #-1: switch to buffer 1
        tyee.write_crc(REG8000_WarpLatCompCoefBufSel_Reg, 0xD9A5)
        #-2: wait for the status to indicate the updated buffer is selected
        while (1 == tyee.read(REG8002_WarpLatCompCoefBufStatus_Reg)):
            pass
        curr_tbuff = 0


def do_skewing(tyee=None, sense=None):
    """
    Performs skewing using Local Transform
    :param tyee: TyeeClass object for accessing the S2D13V42 (Tyee)
    :param sense: RPi Sense HAT object for accessing the Sense HAT 
    :return:
    """

    #select Buffer 0 to start
    tyee.write_crc(REG8000_WarpLatCompCoefBufSel_Reg, 0xD9A5)
    curr_tbuff = 0

    #make sure Local Transform CRC Check is disabled
    tyee.write_crc(REG8028_WarpLatCompCoefCRCEn_Reg, 0x0000)

    #configure the values for local transform buffers 0 and 1
    #-buffer 0 is set to no skewing
    tyee.write_crc(REG8004_WarpLatCompCoefbuf0_a11_15_00_Reg, 0x8000)
    tyee.write_crc(REG8006_WarpLatCompCoefbuf0_a11_16_16_Reg, 0x0000)
    tyee.write_crc(REG8008_WarpLatCompCoefbuf0_a12_15_00_Reg, 0x0000)
    tyee.write_crc(REG800A_WarpLatCompCoefbuf0_a13_15_00_Reg, 0x0000)
    tyee.write_crc(REG800C_WarpLatCompCoefbuf0_a21_15_00_Reg, 0x0000)
    tyee.write_crc(REG800E_WarpLatCompCoefbuf0_a22_15_00_Reg, 0x8000)
    tyee.write_crc(REG8010_WarpLatCompCoefbuf0_a22_16_16_Reg, 0x0000)
    tyee.write_crc(REG8012_WarpLatCompCoefbuf0_a23_15_00_Reg, 0x0000)
    
    #-buffer 1 is set to show skewing
    tyee.write_crc(REG8014_WarpLatCompCoefbuf1_a11_15_00_Reg, 0x8000)
    tyee.write_crc(REG8016_WarpLatCompCoefbuf1_a11_16_16_Reg, 0x0000)
    tyee.write_crc(REG8018_WarpLatCompCoefbuf1_a12_15_00_Reg, 0x0D74)
    tyee.write_crc(REG801A_WarpLatCompCoefbuf1_a13_15_00_Reg, 0xFE5C)
    tyee.write_crc(REG801C_WarpLatCompCoefbuf1_a21_15_00_Reg, 0x06B5)
    tyee.write_crc(REG801E_WarpLatCompCoefbuf1_a22_15_00_Reg, 0x8000)
    tyee.write_crc(REG8020_WarpLatCompCoefbuf1_a22_16_16_Reg, 0x0000)
    tyee.write_crc(REG8022_WarpLatCompCoefbuf1_a23_15_00_Reg, 0xFEA8)

    #set the CRC expected value registers
    tyee.write_crc(REG802A_WarpLatCompCoefbuf0CRC_Reg, 0x7E8D)
    tyee.write_crc(REG802C_WarpLatCompCoefbuf1CRC_Reg, 0x0400)
    
    #clear the Local Transform CRC Error Status
    tyee.write_crc(REG9008_IntIRQ0RawStatus1_Reg, 0x0020)
    
    #enable Local Transform CRC Check
    tyee.write_crc(REG8028_WarpLatCompCoefCRCEn_Reg, 0x0001)

    #initial check for a CRC error
    regval = tyee.read(REG9008_IntIRQ0RawStatus1_Reg)
    if (regval & 0x0020):
        print("\t\tREG[9008] = %04X,  CRC Error occurred" %regval)
    else:
        print("\t\tREG[9008] = %04X,  No CRC Error" %regval)

    #setup variables for the loop
    isLoop = True
    numcycles = 0       #number of cycles that have been done
    maxcycles = 5      #number of cycles to do before ending the loop
    
    #start the loop and run while numcycles < maxcycles
    while isLoop:
        # -1: select the other buffer
        # -2: wait for the status to indicate the other buffer is selected
        if (curr_tbuff == 0):
            #-1: switch to buffer 1
            tyee.write_crc(REG8000_WarpLatCompCoefBufSel_Reg, 0x6E5B)
            #-2: wait for the status to indicate the updated buffer is selected
            while (curr_tbuff == tyee.read(REG8002_WarpLatCompCoefBufStatus_Reg)):
                pass
            curr_tbuff = 1
        else:
            #-1: switch to buffer 0
            tyee.write_crc(REG8000_WarpLatCompCoefBufSel_Reg, 0xD9A5)
            #-2: wait for the status to indicate the updated buffer is selected
            while (curr_tbuff == tyee.read(REG8002_WarpLatCompCoefBufStatus_Reg)):
                pass
            curr_tbuff = 0
            

        #wait for a second for buffer to be updated and visible
        sleep(2)
        #increment cycle counter
        numcycles = numcycles+1
        print("\t\tSkewing Cycle: %d" %numcycles)

        #check for a CRC error
        regval = tyee.read(REG9008_IntIRQ0RawStatus1_Reg)
        if (regval & 0x0020):
            print("\t\tREG[9008] = %04X,  CRC Error occurred" %regval)
        else:
            print("\t\tREG[9008] = %04X,  No CRC Error" %regval)

        #stop the loop once numcycles < maxcycles
        if numcycles >= maxcycles:
            isLoop = False

    #switch to buffer 0 for default view, if necessary
    if (curr_tbuff == 1):
        #-1: switch to buffer 1
        tyee.write_crc(REG8000_WarpLatCompCoefBufSel_Reg, 0xD9A5)
        #-2: wait for the status to indicate the updated buffer is selected
        while (1 == tyee.read(REG8002_WarpLatCompCoefBufStatus_Reg)):
            pass
        curr_tbuff = 0

def do_translate(tyee=None, sense=None):
    """
    Performs translate using Local Transform
    :param tyee: TyeeClass object for accessing the S2D13V42 (Tyee)
    :param sense: RPi Sense HAT object for accessing the Sense HAT 
    :return:
    """

    #select Buffer 0 to start
    tyee.write_crc(REG8000_WarpLatCompCoefBufSel_Reg, 0xD9A5)
    curr_tbuff = 0

    #make sure Local Transform CRC Check is disabled
    tyee.write_crc(REG8028_WarpLatCompCoefCRCEn_Reg, 0x0000)

    #configure the values for local transform buffers 0 and 1
    #-buffer 0 is set to no translate
    tyee.write_crc(REG8004_WarpLatCompCoefbuf0_a11_15_00_Reg, 0x8000)
    tyee.write_crc(REG8006_WarpLatCompCoefbuf0_a11_16_16_Reg, 0x0000)
    tyee.write_crc(REG8008_WarpLatCompCoefbuf0_a12_15_00_Reg, 0x0000)
    tyee.write_crc(REG800A_WarpLatCompCoefbuf0_a13_15_00_Reg, 0x0000)
    tyee.write_crc(REG800C_WarpLatCompCoefbuf0_a21_15_00_Reg, 0x0000)
    tyee.write_crc(REG800E_WarpLatCompCoefbuf0_a22_15_00_Reg, 0x8000)
    tyee.write_crc(REG8010_WarpLatCompCoefbuf0_a22_16_16_Reg, 0x0000)
    tyee.write_crc(REG8012_WarpLatCompCoefbuf0_a23_15_00_Reg, 0x0000)
    
    #-buffer 1 is set to show translate
    tyee.write_crc(REG8014_WarpLatCompCoefbuf1_a11_15_00_Reg, 0x8000)
    tyee.write_crc(REG8016_WarpLatCompCoefbuf1_a11_16_16_Reg, 0x0000)
    tyee.write_crc(REG8018_WarpLatCompCoefbuf1_a12_15_00_Reg, 0x0000)
    tyee.write_crc(REG801A_WarpLatCompCoefbuf1_a13_15_00_Reg, 0xFC00)
    tyee.write_crc(REG801C_WarpLatCompCoefbuf1_a21_15_00_Reg, 0x0000)
    tyee.write_crc(REG801E_WarpLatCompCoefbuf1_a22_15_00_Reg, 0x8000)
    tyee.write_crc(REG8020_WarpLatCompCoefbuf1_a22_16_16_Reg, 0x0000)
    tyee.write_crc(REG8022_WarpLatCompCoefbuf1_a23_15_00_Reg, 0xFD60)

    #set the CRC expected value registers
    tyee.write_crc(REG802A_WarpLatCompCoefbuf0CRC_Reg, 0x7E8D)
    tyee.write_crc(REG802C_WarpLatCompCoefbuf1CRC_Reg, 0x7D32)

    #clear the Local Transform CRC Error Status
    tyee.write_crc(REG9008_IntIRQ0RawStatus1_Reg, 0x0020)

    #enable Local Transform CRC Check
    tyee.write_crc(REG8028_WarpLatCompCoefCRCEn_Reg, 0x0001)

    #initial check for a CRC error
    regval = tyee.read(REG9008_IntIRQ0RawStatus1_Reg)
    if (regval & 0x0020):
        print("\t\tREG[9008] = %04X,  CRC Error occurred" %regval)
    else:
        print("\t\tREG[9008] = %04X,  No CRC Error" %regval)

    #setup variables for the loop
    isLoop = True
    numcycles = 0       #number of cycles that have been done
    maxcycles = 5      #number of cycles to do before ending the loop
    
    #start the loop and run while numcycles < maxcycles
    while isLoop:
        # -1: select the other buffer
        # -2: wait for the status to indicate the other buffer is selected
        if (curr_tbuff == 0):
            #-1: switch to buffer 1
            tyee.write_crc(REG8000_WarpLatCompCoefBufSel_Reg, 0x6E5B)
            #-2: wait for the status to indicate the updated buffer is selected
            while (curr_tbuff == tyee.read(REG8002_WarpLatCompCoefBufStatus_Reg)):
                pass
            curr_tbuff = 1
        else:
            #-1: switch to buffer 0
            tyee.write_crc(REG8000_WarpLatCompCoefBufSel_Reg, 0xD9A5)
            #-2: wait for the status to indicate the updated buffer is selected
            while (curr_tbuff == tyee.read(REG8002_WarpLatCompCoefBufStatus_Reg)):
                pass
            curr_tbuff = 0
            

        #wait for a second for buffer to be updated and visible
        sleep(2)
        #increment cycle counter
        numcycles = numcycles+1
        print("\t\tTranslate Cycle: %d" %numcycles)

        #check for a CRC error
        regval = tyee.read(REG9008_IntIRQ0RawStatus1_Reg)
        if (regval & 0x0020):
            print("\t\tREG[9008] = %04X,  CRC Error occurred" %regval)
        else:
            print("\t\tREG[9008] = %04X,  No CRC Error" %regval)

        #stop the loop once numcycles < maxcycles
        if numcycles >= maxcycles:
            isLoop = False

    #switch to buffer 0 for default view, if necessary
    if (curr_tbuff == 1):
        #-1: switch to buffer 1
        tyee.write_crc(REG8000_WarpLatCompCoefBufSel_Reg, 0xD9A5)
        #-2: wait for the status to indicate the updated buffer is selected
        while (1 == tyee.read(REG8002_WarpLatCompCoefBufStatus_Reg)):
            pass
        curr_tbuff = 0
    
    #clear the Local Transform CRC Error Status
    tyee.write_crc(REG9008_IntIRQ0RawStatus1_Reg, 0x0020)

def main():
    """
    This is the routine the sample code is run from.
    In general, it's better practice to not run from __main__
    :return: None
    """
    tyee = TyeeClass()
    sense = SenseHat()

    print("Starting Local Transform example...")

    #initialize Tyee
    print("\tInitializing Tyee...")
    init_platform(tyee=tyee, sense=sense)
    
    #load the image
    print("\tLoading image...")
    do_loadimages(tyee=tyee, sense=sense)
    sleep(3)

    #perform rotation using local transforms with Double Buffering
    print("\tEntering Rotation Loop")
    do_rotation(tyee=tyee, sense=sense)

    #perform scaling using local transforms with Double Buffering
    print("\tEntering Scaling Loop")
    do_scaling(tyee=tyee, sense=sense)    

    #perform skewing using local transforms with Double Buffering
    print("\tEntering Skewing Loop")
    do_skewing(tyee=tyee, sense=sense)    

    #perform translate using local transforms with Double Buffering
    print("\tEntering Translate Loop")
    do_translate(tyee=tyee, sense=sense)    

    print("...Local Transform example complete")
    sense.clear(BLACK)


if __name__ == "__main__":
    main()
