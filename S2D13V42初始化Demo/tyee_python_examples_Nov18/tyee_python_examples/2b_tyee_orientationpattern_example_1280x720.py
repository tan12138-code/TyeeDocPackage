"""
Tyee Orientation Pattern Example
Python script for Rpi that demonstrates how to enable the Orientation Pattern
using the S2D13V42 (Tyee) ECC evaluation board.

The script enables the Orientation Pattern using the Pattern Generator.

NOTE: The Pattern Generator select bits in REG[2000h] must be set while in INIT mode
      (before System Init is Triggered using REG[0010h]).


(C)SEIKO EPSON CORPORATION 2022. All rights reserved.
---------------------------------------------------------------
 Requires:    - Rpi 3+ or 4
              - SenseHat sensor board
              - S2D13V42 (Tyee) ECC eval board
              - HDMI display capable of displaying the target resolution
              - Total Phase Aardvark SPI Adapter
 demonstrates - Orientation Pattern
---------------------------------------------------------------
"""
#import time
#import numpy as np
#from PIL import Image
from sense_hat import SenseHat

from tyee import TyeeClass
from device_regs import REG000_RevCode_Reg, REG002_ProdCode_Reg, \
    REG010_InitTrig_Reg, REG2000_SelfPatGenSel_Reg


# CONFIGURATION VARIABLES
# DISP_WIDTH and DISP_HEIGHT must match the RPi display configuration as set in /boot/config.txt
DISP_WIDTH = 1280
DISP_HEIGHT = 720
DISP_LAYERS = 3     # R, G, B

# Tyee configuration file in .CSV format
CFG_FILE = "/home/pi/tyeesample/tyee_sample_settings_nosysinit_1280x720.csv"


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
    sense.show_letter("P", text_colour=GRN)

    # Display rev-code and prod-code
    rcode = tyee.read(REG000_RevCode_Reg)
    pcode = tyee.read(REG002_ProdCode_Reg)
    print(f"\tTyee product code: 0x{pcode:04X}     revision code: 0x{rcode:04X}")

    # Configure the Tyee according a predetermined configuration.
    tyee.load_csv(CFG_FILE)


def do_pattern_generator(tyee=None, sense=None):
    """
    Enables the Orientation Pattern
    :param tyee: TyeeClass object for accessing the S2D13V42 (Tyee)
    :param sense: RPi Sense HAT object for accessing the Sense HAT 
    :return:
    """

    #enable Pattern Generator with Orientation Pattern
    tyee.write_crc(REG2000_SelfPatGenSel_Reg, 0x0003)
    


def main():
    """
    This is the routine the sample code is run from.
    In general, it's better practice to not run from __main__
    :return: None
    """
    tyee = TyeeClass()
    sense = SenseHat()

    print("Starting Orientation Pattern example...")

    #initialize Tyee, but don't trigger System Init
    print("\tInitializing Tyee...")
    init_platform(tyee=tyee, sense=sense)

    #set the pattern generator select bits
    print("\tSetting Orientation Pattern...")
    do_pattern_generator(tyee=tyee, sense=sense)
    
    #trigger a System Init
    print("\tSystem Initialization Triggered...")
    tyee.write_crc(REG010_InitTrig_Reg, 0x0001)
    tyee.write_crc(REG010_InitTrig_Reg, 0x0000)
    
    print("...Orientation Pattern example complete")
    sense.clear(BLACK)


if __name__ == "__main__":
    main()
