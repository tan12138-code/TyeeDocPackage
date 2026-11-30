"""
Tyee Local Transform Example
Python script for Rpi that demonstrates how to perform local transforms using
the S2D13V42 (Tyee) ECC evaluation board.

Uses:   - Double Buffering
        - Local Transform CRC is enabled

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
from crc16 import calc_crc16


# CONFIGURATION VARIABLES
# DISP_WIDTH and DISP_HEIGHT must match the RPi display configuration as set in /boot/config.txt
DISP_WIDTH = 1280
DISP_HEIGHT = 720
DISP_LAYERS = 3     # R, G, B

# Tyee configuration file in .CSV format
CFG_FILE = "/home/pi/tyeesample/tyee_sample_settings_basic_1280x720.csv"

#images to be displayed
BG_IMAGE = "/home/pi/tyeesample/images/bg_sample_1280x720.jpg"
NAR1_IMAGE = "/home/pi/tyeesample/images/70kmh_onblack_92x46.jpg"
NAR1_STARTX = 582
NAR1_STARTY = 400
NAR1_WIDTH = 92
NAR1_HEIGHT = 46
NAR2_IMAGE = "/home/pi/tyeesample/images/70round_onblack_54x50.jpg"
NAR2_STARTX = 600
NAR2_STARTY = 470
NAR2_WIDTH = 54
NAR2_HEIGHT = 50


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
    sense.show_letter("L", text_colour=BLU)

    # Display rev-code and prod-code
    rcode = tyee.read(REG000_RevCode_Reg)
    pcode = tyee.read(REG002_ProdCode_Reg)
    print(f"\tTyee product code: 0x{pcode:04X}     revision code: 0x{rcode:04X}")

    # Configure the Tyee according a predetermined configuration.
    tyee.load_csv(CFG_FILE)
    
    #configure the Non-AR regions
    tyee.write_crc(REG4008_NonAR_0_XStart_Reg, NAR1_STARTX+2)   # NonAR_0_Xstart Register
    tyee.write_crc(REG400A_NonAR_0_Ystart_Reg, NAR1_STARTY+2)   # NonAR_0_Ystart Register
    tyee.write_crc(REG400C_NonAR_0_Width_Reg, NAR1_WIDTH-4)   # NonAR_0_Width Register
    tyee.write_crc(REG400E_NonAR_0_Height_Reg, NAR1_HEIGHT-4)   # NonAR_0_Height Register
    tyee.write_crc(REG4010_NonAR_1_XStart_Reg, NAR2_STARTX+2)   # NonAR_1_Xstart Register
    tyee.write_crc(REG4012_NonAR_1_Ystart_Reg, NAR2_STARTY+2)   # NonAR_1_Ystart Register
    tyee.write_crc(REG4014_NonAR_1_Width_Reg, NAR2_WIDTH-4)   # NonAR_1_Width Register
    tyee.write_crc(REG4016_NonAR_1_Height_Reg, NAR2_HEIGHT-4)   # NonAR_1_Height Register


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
    nar1 = Image.open(NAR1_IMAGE)
    nar2 = Image.open(NAR2_IMAGE)
    
    #save the image sizess
    nar1_width, nar1_height = nar1.size
    nar2_width, nar2_height = nar2.size

    #add the Non-AR hud elements
    nar1offset = (NAR1_STARTX,NAR1_STARTY)
    nar2offset = (NAR2_STARTX, NAR2_STARTY)
    bgim.paste( nar1, nar1offset)
    bgim.paste( nar2, nar2offset)

    #now prep the image to display
    n = np.array(bgim)
    n = n[:,:,::-1]
    fb[:] = n
    
    #close the images
    bgim.close()
    nar1.close()
    nar2.close()


def do_localtransform(tyee=None, sense=None):
    """
    Performs a series of Local Transforms
    :param tyee: TyeeClass object for accessing the S2D13V42 (Tyee)
    :param sense: RPi Sense HAT object for accessing the Sense HAT 
    :return:
    """

    #setup initial buffer values - needed for CRC calcs
    buffer0 = [0x8000, 0x0000, 0x0000, 0x0000, 0x0000, 0x8000, 0x0000, 0x0000 ]
    buffer1 = [0x8000, 0x0000, 0x0000, 0x0000, 0x0000, 0x8000, 0x0000, 0x0000 ]
    
    #configure the initial values for local transform buffer 0
    tyee.write_crc(REG8004_WarpLatCompCoefbuf0_a11_15_00_Reg, buffer0[0])
    tyee.write_crc(REG8006_WarpLatCompCoefbuf0_a11_16_16_Reg, buffer0[1])
    tyee.write_crc(REG8008_WarpLatCompCoefbuf0_a12_15_00_Reg, buffer0[2])
    tyee.write_crc(REG800A_WarpLatCompCoefbuf0_a13_15_00_Reg, buffer0[3])
    tyee.write_crc(REG800C_WarpLatCompCoefbuf0_a21_15_00_Reg, buffer0[4])
    tyee.write_crc(REG800E_WarpLatCompCoefbuf0_a22_15_00_Reg, buffer0[5])
    tyee.write_crc(REG8010_WarpLatCompCoefbuf0_a22_16_16_Reg, buffer0[6])
    tyee.write_crc(REG8012_WarpLatCompCoefbuf0_a23_15_00_Reg, buffer0[7])

    #configure the initial values for local transform buffer 1
    tyee.write_crc(REG8014_WarpLatCompCoefbuf1_a11_15_00_Reg, buffer1[0])
    tyee.write_crc(REG8016_WarpLatCompCoefbuf1_a11_16_16_Reg, buffer1[1])
    tyee.write_crc(REG8018_WarpLatCompCoefbuf1_a12_15_00_Reg, buffer1[2])
    tyee.write_crc(REG801A_WarpLatCompCoefbuf1_a13_15_00_Reg, buffer1[3])
    tyee.write_crc(REG801C_WarpLatCompCoefbuf1_a21_15_00_Reg, buffer1[4])
    tyee.write_crc(REG801E_WarpLatCompCoefbuf1_a22_15_00_Reg, buffer1[5])
    tyee.write_crc(REG8020_WarpLatCompCoefbuf1_a22_16_16_Reg, buffer1[6])
    tyee.write_crc(REG8022_WarpLatCompCoefbuf1_a23_15_00_Reg, buffer1[7])

    #calculate the default CRC values
    crc0 = 0xFFFF
    for i in buffer0:
        crc0 = calc_crc16(crc0, i, bits=16)
    #print("CRC0: %04X" %crc0)

    crc1 = 0xFFFF
    for i in buffer1:
        crc1 = calc_crc16(crc1, i, bits=16)
    #print("CRC1 = %04X" %crc1)

    #program the starting CRC values
    tyee.write_crc(REG802A_WarpLatCompCoefbuf0CRC_Reg, crc0)
    tyee.write_crc(REG802C_WarpLatCompCoefbuf1CRC_Reg, crc1)

    #set Local transform buffer to Buffer 0
    tyee.write_crc(REG8000_WarpLatCompCoefBufSel_Reg, 0xD9A5)
    curr_tbuff = 0

    #enable local transform CRC check
    tyee.write_crc(REG8028_WarpLatCompCoefCRCEn_Reg, 0x0001)

    #check for local transform CRC error
    regval = tyee.read(REG9008_IntIRQ0RawStatus1_Reg)
    if (regval & 0x0020):
        print("\t\tREG[9008] = %04X,  CRC Error occurred" %regval)
    else:
        print("\t\tREG[9008] = %04X,  No CRC Error" %regval)
        

    #setup variables for the loop
    isLoop = True
    offsetmax = 20
    offsetdir = 0    #0=positive, 1=negative
    hoffset = 0
    voffset = 0
    numcycles = 0       #number of cycles that have been done
    maxcycles = 20      #number of cycles to do before ending the loop
    
    #start the loop and run while numcycles < maxcycles
    while isLoop:
        #reset variables for programming Tyee Local Transform registers
        horiz_transform = 0x0000     #horizontal direction
        vert_transform = 0x0000     #vertical direction

        #calculate the Transform values using the "current" offset values
        if (voffset >=0):
            vert_transform = (np.uint16(voffset) & 0xFFF) <<4       #convert to 12.4 frac comp
        else:
            vert_transform = np.uint16(abs(voffset))
            vert_transform = ((~vert_transform +1) & 0xFFF) <<4       #convert to 2's comp and 12.4 frac comp

        if (hoffset >=0):
            horiz_transform = (np.uint16(hoffset) & 0xFFF) <<4       #convert to 12.4 frac comp
        else:
            horiz_transform = np.uint16(abs(hoffset))
            horiz_transform = ((~horiz_transform +1) & 0xFFF) <<4       #convert to 2's comp and 12.4 frac comp

        #update the Tyee registers for the Local Transform
        # -1:load new horizontal and vertical register values into the CRC calc buffer
        # -2: calculate the new CRC value for buffer1 and program it
        # -3: update coefficients in non-selected buffer
        # -4: select the updated buffer
        # -5: wait for the status to indicate the updated buffer is selected
        if (curr_tbuff == 0):
            #-1: load new horizontal and vertical register values into the CRC calc buffer
            buffer1[3] = horiz_transform
            buffer1[7] = vert_transform

            #-2: calculate the new CRC value for buffer1 and program it
            crc = 0xFFFF
            for i in buffer1:
                crc = calc_crc16(crc, i, bits=16)
            tyee.write_crc(REG802C_WarpLatCompCoefbuf1CRC_Reg, crc)

            #-3: write coefficients to buffer 1
            tyee.write_crc(REG801A_WarpLatCompCoefbuf1_a13_15_00_Reg, horiz_transform)   # horizontal
            tyee.write_crc(REG8022_WarpLatCompCoefbuf1_a23_15_00_Reg, vert_transform)   # vertical
            #-4: switch to buffer 1
            tyee.write_crc(REG8000_WarpLatCompCoefBufSel_Reg, 0x6E5B)
            #-5: wait for the status to indicate the updated buffer is selected
            while (curr_tbuff == tyee.read(REG8002_WarpLatCompCoefBufStatus_Reg)):
                pass
            curr_tbuff = 1
        else:
            #-1: load new horizontal and vertical register values into the CRC calc buffer
            buffer0[3] = horiz_transform
            buffer0[7] = vert_transform

            #-2: calculate the new CRC value for buffer1 and program it
            crc = 0xFFFF
            for i in buffer0:
                crc = calc_crc16(crc, i, bits=16)
            tyee.write_crc(REG802A_WarpLatCompCoefbuf0CRC_Reg, crc)

            #-3: write coefficients to buffer 0
            tyee.write_crc(REG800A_WarpLatCompCoefbuf0_a13_15_00_Reg, horiz_transform)   # horizontal
            tyee.write_crc(REG8012_WarpLatCompCoefbuf0_a23_15_00_Reg, vert_transform)   # vertical
            #-4: switch to buffer 0
            tyee.write_crc(REG8000_WarpLatCompCoefBufSel_Reg, 0xD9A5)
            #-5: wait for the status to indicate the updated buffer is selected
            while (curr_tbuff == tyee.read(REG8002_WarpLatCompCoefBufStatus_Reg)):
                pass
            curr_tbuff = 0
            

        #Uncomment to see the CRC Expected and Calculated Values
        # crcbuf0 = tyee.read(REG802A_WarpLatCompCoefbuf0CRC_Reg)
        # crcbuf1 = tyee.read(REG802C_WarpLatCompCoefbuf1CRC_Reg)
        # crccalc = tyee.read(REG802E_WarpLatCompCoefCalcCRC_Reg)
        # print("\t\tCRC Buf 0: %04X,  CRC Buf 1: %04X" %(crcbuf0,crcbuf1))
        # print("\t\tCRC Calc Value: %04X" %crccalc)

        #check for local transform CRC error
        regval = tyee.read(REG9008_IntIRQ0RawStatus1_Reg)
        if (regval & 0x0020):
            print("\t\tREG[9008] = %04X,  CRC Error occurred" %regval)
        else:
            print("\t\tREG[9008] = %04X,  No CRC Error" %regval)

        #increment/decrement the local transform value
        if offsetdir == 0:
            hoffset = hoffset +2
            voffset = voffset +2
        else:    
            hoffset = hoffset -2
            voffset = voffset -2
        
        #when range is reached (+/-20), change the direction
        if hoffset >= 20:
            offsetdir = 1
            numcycles = numcycles+1     #increment cycle counter
            print("\tCycle: %d,  direction reversed" %numcycles)
        elif hoffset <=-20:
            offsetdir = 0
            numcycles = numcycles+1     #increment cycle counter
            print("\tCycle: %d,  direction reversed" %numcycles)

        #stop the loop once numcycles < maxcycles
        if numcycles >= maxcycles:
            isLoop = False
    
    #reset the values for the local transform buffers
    tyee.write_crc(REG800A_WarpLatCompCoefbuf0_a13_15_00_Reg, 0x0000)    # horizontal
    tyee.write_crc(REG8012_WarpLatCompCoefbuf0_a23_15_00_Reg, 0x0000)   # vertical
    tyee.write_crc(REG801A_WarpLatCompCoefbuf1_a13_15_00_Reg, 0x0000)   # horizontal
    tyee.write_crc(REG8022_WarpLatCompCoefbuf1_a23_15_00_Reg, 0x0000)   # vertical    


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
    
    #load the images
    print("\tLoading images...")
    do_loadimages(tyee=tyee, sense=sense)
    sleep(3)

    #perform a local transform with Double Buffering
    print("\tEntering Local Transform Loop")
    print("\tNon-AR Regions Active")
    do_localtransform(tyee=tyee, sense=sense)

    print("...Local Transform example complete")
    sense.clear(BLACK)


if __name__ == "__main__":
    main()
