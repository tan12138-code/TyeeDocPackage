"""
Tyee Check IRQs
Python script for Rpi that displays the current IRQ values
using the S2D13V42 (Tyee) ECC evaluation board.

(C)SEIKO EPSON CORPORATION 2022. All rights reserved.
---------------------------------------------------------------
 Requires:    - Rpi 3+ or 4
              - SenseHat sensor board
              - S2D13V42 (Tyee) ECC eval board
              - HDMI display capable of displaying the target resolution
              - Total Phase Aardvark SPI Adapter
 demonstrates - displays IRQ register values 
---------------------------------------------------------------
"""
#import time
#import numpy as np
from sense_hat import SenseHat

from tyee import TyeeClass
from device_regs import REG000_RevCode_Reg, REG002_ProdCode_Reg, \
    REG9006_IntIRQ0RawStatus0_Reg, REG9008_IntIRQ0RawStatus1_Reg, \
    REG900A_IntIRQMaskedStatus0_Reg, REG900C_IntIRQMaskedStatus1_Reg, \
    REG900E_IntIRQ0Control0_Reg, REG9010_IntIRQ0Control1_Reg, \
    REG9012_IntIRQ1RawStatus_Reg, REG9014_ErrBlankCtrl0_Reg, \
    REG9016_ErrBlankCtrl1_Reg
    

# CONFIGURATION VARIABLES
# DISP_WIDTH and DISP_HEIGHT must match the RPi display configuration as set in /boot/config.txt
DISP_WIDTH = 1280
DISP_HEIGHT = 720
DISP_LAYERS = 3     # R, G, B

# Tyee configuration file in .CSV format
CFG_FILE = "/home/pi/tyeesample/tyee_sample_settings.csv"

# Constants for use with Sense HAT functions.
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GRN = (0, 255, 0)
BLU = (0, 0, 255)


def init_platform(tyee=None, sense=None) -> None:
    """
    In this sample, hardware initialization consists of three steps
    1) Prepare the Rpi Sense HAT for use
    ***Does NOT configure TYEE
    :return: None
    """

    # 1) Prepare the Rpi Sense HAT for use.
    sense.clear(WHITE)
    sense.show_letter("I", text_colour=GRN)

    # 3) Configure the Tyee according a predetermined configuration.
    #    After loading the CSV file, ensure certain registers, required by this sample
    #    are set to good default values.

    # Display Revision Code and Product Code
    rcode = tyee.read(REG000_RevCode_Reg)
    pcode = tyee.read(REG002_ProdCode_Reg)
    print(f"Tyee product code: 0x{pcode:04X}     revision code: 0x{rcode:04X}")


def do_checkIRQs(tyee=None, sense=None):
    """
    Reads the IRQ Registers and displays results
    :param tyee: TyeeClass object for accessing the S2D13V42 (Tyee)
    :param sense: RPi Sense HAT object for accessing the Sense HAT .
    :return:
    """
    #fill some values in the scratch registers
    regval = tyee.read(REG9006_IntIRQ0RawStatus0_Reg)
    print("REG[9006] IRQ Raw Status 0: %04X" %regval)

    regval = tyee.read(REG9008_IntIRQ0RawStatus1_Reg)
    print("REG[9008] IRQ Raw Status 1: %04X" %regval)

    regval = tyee.read(REG900A_IntIRQMaskedStatus0_Reg)
    print("REG[900A] IRQ Masked Status 0: %04X" %regval)

    regval = tyee.read(REG900C_IntIRQMaskedStatus1_Reg)
    print("REG[900C] IRQ Masked Status 1: %04X" %regval)

    regval = tyee.read(REG900E_IntIRQ0Control0_Reg)
    print("REG[900E] IRQ0 Control 0: %04X" %regval)
    
    regval = tyee.read(REG9010_IntIRQ0Control1_Reg)
    print("REG[9010] IRQ0 Control 1: %04X" %regval)
    
    regval = tyee.read(REG9012_IntIRQ1RawStatus_Reg)
    print("REG[9012] IRQ1 Raw Status: %04X" %regval)
    
    regval = tyee.read(REG9014_ErrBlankCtrl0_Reg)
    print("REG[9014] Error Blank Control 0: %04X" %regval)

    regval = tyee.read(REG9016_ErrBlankCtrl1_Reg)
    print("REG[9016] Error Blank Control 1: %04X" %regval)


def main():
    """
    This is the routine the sample code is run from.
    In general, it's better practice to not run from __main__
    :return: None
    """
    tyee = TyeeClass()
    sense = SenseHat()
    
    print("Reading IRQ Register Values...")

    init_platform(tyee=tyee, sense=sense)
    do_checkIRQs(tyee=tyee, sense=sense)
    
    print("...Tyee IRQ Register Read complete")
    sense.clear(BLACK)


if __name__ == "__main__":
    main()
