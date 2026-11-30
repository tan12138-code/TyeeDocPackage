"""
Tyee Input Blinding Detection Example
Python script for Rpi that demonstrates Blinding Detection
using the S2D13V42 (Tyee) ECC evaluation board.

Uses:   - 
        - 


(C)SEIKO EPSON CORPORATION 2022. All rights reserved.
---------------------------------------------------------------
 Requires:    - Rpi 3+ or 4
              - SenseHat sensor board
              - S2D13V42 (Tyee) ECC eval board
              - HDMI display capable of displaying the target resolution
              - Total Phase Aardvark SPI Adapter
 demonstrates - Blinding Detection  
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
BAD_IMAGE = "/home/pi/tyeesample/images/bg_sample_1280x720_blinding.jpg"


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
    sense.show_letter("B", text_colour=BLU)

    # Display rev-code and prod-code
    rcode = tyee.read(REG000_RevCode_Reg)
    pcode = tyee.read(REG002_ProdCode_Reg)
    print(f"\tTyee product code: 0x{pcode:04X}     revision code: 0x{rcode:04X}\n")

    # Configure the Tyee according a predetermined configuration.
    tyee.load_csv(CFG_FILE)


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
    

def do_loadbadimage(tyee=None, sense=None):
    #setup the fb geometry
    w = DISP_WIDTH
    h = DISP_HEIGHT
    c = DISP_LAYERS

    #map the fb
    fb = np.memmap('/dev/fb0', dtype='uint8', mode='w+', shape=(h,w,c))
    
    #open the images
    bgim = Image.open(BAD_IMAGE)

    #now prep the image to display
    n = np.array(bgim)
    n = n[:,:,::-1]
    fb[:] = n
    
    #close the images
    bgim.close()


#perform the blinding detection
#------------------------------
def do_blinding(tyee=None, sense=None) -> bool:
    """
    Performs Blinding Detection
    :param tyee: TyeeClass object for accessing the S2D13V42 (Tyee)
    :param sense: RPi Sense HAT object for accessing the Sense HAT 
    :return: bool for pass/fail
    """

    #set default return value
    return_val = True

    #setup blinding detection coefficients
    tyee.write_crc(REG901A_BlindDetCoef0_Reg, 0x1C32)
    tyee.write_crc(REG901C_BlindDetCoef1_Reg, 0x0016)

    #set threshold value so "badimage" will trigger
    #Note: to evaluate potential blinding thresholds, set the threshold
    #      as zero and display a "good" image. A zero threshold will 
    #      trigger an error and capture the brightness values in REG[9028]~[902A]
    #Note: the brightness value for the "good image" is 0x00355025 so we will set the
    #      threshold to 0x00400000
    tyee.write_crc(REG901E_BlindThresh1_0_Reg, 0x0000)
    tyee.write_crc(REG9020_BlindThresh1_1_Reg, 0x0040)
    
    #set de-bounce to 1 (register is value+1)
    tyee.write_crc(REG9026_BlindDebounceThresh_Reg, 0x0000)
    
    #clear status
    tyee.write_crc(REG9006_IntIRQ0RawStatus0_Reg, 0x2000)
    
    #enable the error on IRQ0 and monitor IRQ0 
    tyee.write_crc(REG900E_IntIRQ0Control0_Reg, 0x2000)
    
    #enable blinding detection
    tyee.write_crc(REG9018_BlindDetEn_Reg, 0x0001)
    
    #wait for at least 1 frame
    print("\tLoading Good Image")
    sleep(0.5)
    
    #check for triggered
    status = tyee.read(REG9006_IntIRQ0RawStatus0_Reg)
    if (status & 0x2000):
        print("\tBlinding Error Detected: REG[9006] = 0x%04X" %status)
        errval1 = tyee.read(REG9028_BlindErrorValue1_Reg)
        errval2 = tyee.read(REG902A_BlindErrorValue2_Reg)
        print("\tError Val (Brightness):  0x%04X%04X\n" %(errval2,errval1))
        tyee.write_crc(REG9006_IntIRQ0RawStatus0_Reg, 0x2000)  #clear status
        return_val = False   #this is an error and shouldn't trigger
    else:
        print("\tBlinding Error Not Detected: REG[9006] = 0x%04X\n" %status)
    sleep(2)

    #tyee.write_crc(REG901E_BlindThresh1_0_Reg, 0x0000)
    #tyee.write_crc(REG9020_BlindThresh1_1_Reg, 0x0000)

    #now send bad image to display
    print("\tNow loading Bad Image")
    do_loadbadimage(tyee=tyee, sense=sense)

    #wait for at least 1 frame
    sleep(0.5)
    
    #check for triggered
    status = tyee.read(REG9006_IntIRQ0RawStatus0_Reg)
    if (status & 0x2000):
        print("\tBlinding Error Detected: REG[9006] = 0x%04X" %status)
        errval1 = tyee.read(REG9028_BlindErrorValue1_Reg)
        errval2 = tyee.read(REG902A_BlindErrorValue2_Reg)
        print("\tError Val (Brightness):  0x%04X%04X\n" %(errval2,errval1))
        tyee.write_crc(REG9006_IntIRQ0RawStatus0_Reg, 0x2000)  #clear status
    else:
        print("\tBlinding Error Not Detected: REG[9006] = 0x%04X\n" %status)
    sleep(2)

    return return_val


def main():
    """
    This is the routine the sample code is run from.
    In general, it's better practice to not run from __main__
    :return: None
    """
    tyee = TyeeClass()
    sense = SenseHat()

    print("Starting Blinding Detection example...")

    #initialize Tyee
    print("\tInitializing Tyee...")
    init_platform(tyee=tyee, sense=sense)
    
    #load the image
    #print("\tLoading image...")
    do_loadimages(tyee=tyee, sense=sense)
    sleep(3)

    #perform Blinding Detection
    #print("\tEntering Input Image Resolution Check")
    do_blinding(tyee=tyee, sense=sense)

    print("...Blinding Detection example complete")
    sense.clear(BLACK)


if __name__ == "__main__":
    main()
