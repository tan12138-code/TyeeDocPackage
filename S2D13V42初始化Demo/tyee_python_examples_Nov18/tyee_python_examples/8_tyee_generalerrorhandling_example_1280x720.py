"""
Tyee Generic IRQ0 Error Example
Python script for Rpi that demonstrates how to setup and handle a Generic IRQ0 Error
using the S2D13V42 (Tyee) ECC evaluation board.

NOTE: This example script is designed to provide the basic flow for setup and handling
      of an IRQ0 error. Some errors may require addional registers to be set. Refer to the
      S2D13V42 Hardware Specification for details.


(C)SEIKO EPSON CORPORATION 2022. All rights reserved.
---------------------------------------------------------------
 Requires:    - Rpi 3+ or 4
              - SenseHat sensor board
              - S2D13V42 (Tyee) ECC eval board
              - HDMI display capable of displaying the target resolution
              - Total Phase Aardvark SPI Adapter
 demonstrates - Generic IRQ0 Error
---------------------------------------------------------------
"""

from time import sleep
from sense_hat import SenseHat
from out import *

from tyee import TyeeClass
from device_regs import *


# Tyee configuration file in .CSV format
CFG_FILE = "/home/pi/tyeesample/tyee_sample_settings_basic_1280x720.csv"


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
    sense.show_letter("E", text_colour=BLU)

    # Display rev-code and prod-code
    rcode = tyee.read(REG000_RevCode_Reg)
    pcode = tyee.read(REG002_ProdCode_Reg)
    print(f"\t\tTyee product code: 0x{pcode:04X}     revision code: 0x{rcode:04X}")

    # Configure the Tyee according a predetermined configuration.
    tyee.load_csv(CFG_FILE)


def do_errorsetup(tyee=None, sense=None):
    """
    Performs Generic IRQ0 Error Setup
    :param tyee: TyeeClass object for accessing the S2D13V42 (Tyee)
    :param sense: RPi Sense HAT object for accessing the Sense HAT 
    :return: none
    
    Uses: 
         - REG[9006] - Interrupt IRQ0 Raw Status Register 0
         - REG[9008] - Interrupt IRQ0 Raw Status Register 1
         - REG[900A] - Interrupt IRQ0 Masked Status Register 0
         - REG[900C] - Interrupt IRQ0 Masked Status Register 1
         - REG[900E] - Interrupt IRQ0 Control Register 0
         - REG[9010] - Interrupt IRQ0 Control Register 1
         - REG[9014] - Error Blank Control Register 0
         - REG[9016] - Error Blank Control Register 1
    """

    #Clear the interrupts
    #Ensure the interrupts to be used is clear by writing a "1" to the Raw Status bits
    #Alternately, to ensure all interrupts are clear write 0xFFFF to both Raw Status registers
    #as shown by the commands shown below 
    print("\tClear the Raw Status registers")
    tyee.write_crc(REG9006_IntIRQ0RawStatus0_Reg, 0xFFFF)
    tyee.write_crc(REG9008_IntIRQ0RawStatus1_Reg, 0xFFFF)

    #confirm the interrupt statuses are clear by reading the Raw Status registers
    print("\tConfirm the Raw Status registers are clear")
    rstatus0 = tyee.read(REG9006_IntIRQ0RawStatus0_Reg)
    rstatus1 = tyee.read(REG9008_IntIRQ0RawStatus1_Reg)
    print("\t\tREG[9006] = 0x%04X,  REG[9008] = 0x%04X" %(rstatus0,rstatus1))

    #Enable the IRQ0 Interrupts
    #Each bit in the Enable Registers controls a specific error and when these bits are
    #enabled the error will cause an interrupt on IRQ0. Also, the statuses will be shown
    #in the Masked Status bits
    #For this example we will enable the:
    #  - System Controller Error
    #  - Output Resolution Mismatch Error
    #  - Rx Input Clock Stop Error
    #  - Line Buffer Integrity Check Error
    print("\tEnable the chosen error checks for IRQ0")
    tyee.write_crc(REG900E_IntIRQ0Control0_Reg, 0x9002)
    tyee.write_crc(REG9010_IntIRQ0Control1_Reg, 0x0008)

    #If required, enable the Blank Enable function for the errors
    #For the example, the Rx Input Clock Stop Error does not need to set the Blank Enable
    #because the display is automatically blanked if the error occurs
    print("\tEnable the blank function for required error checks for IRQ0")
    tyee.write_crc(REG9014_ErrBlankCtrl0_Reg, 0x0008) #enable Blank on error
    tyee.write_crc(REG9016_ErrBlankCtrl1_Reg, 0x0008) #enable Blank on error


def do_errorhandling(tyee=None, sense=None):
    """
    Performs Generic IRQ0 Error Handling
    :param tyee: TyeeClass object for accessing the S2D13V42 (Tyee)
    :param sense: RPi Sense HAT object for accessing the Sense HAT 
    :return: none
    
    Uses: 
         - REG[9006] - Interrupt IRQ0 Raw Status Register 0
         - REG[9008] - Interrupt IRQ0 Raw Status Register 1
         - REG[900A] - Interrupt IRQ0 Masked Status Register 0
         - REG[900C] - Interrupt IRQ0 Masked Status Register 1
    """
    
    #The status of the Errors can be monitored using the IRQ0 pin, or by polling the
    #Raw Status bits. If an error is detected via the IRQ0 pin, the error type
    #should be confirmed by reading the IRQ0 Raw Status
    #(REG[9006]~[9008] or IRQ0 Masked Status (REG[900A]~[900C]
    
    #For this example, IRQ0 has been triggered and the actual error can be confirmed
    #using either the Raw or Masked status bits. The following 2 commands read the
    #Raw Status registers
    print("\tConfirm the actual error that triggered IRQ0")
    rstatus0 = tyee.read(REG9006_IntIRQ0RawStatus0_Reg)
    rstatus1 = tyee.read(REG9008_IntIRQ0RawStatus1_Reg)
    print("\t\tREG[9006] = 0x%04X,  REG[9008] = 0x%04X" %(rstatus0,rstatus1))
    
    #=====================================================
    #Correct the problem causing the error
    #=====================================================
    
    #Once the cause of the IRQ0 interrupt is determined, it can be cleared by:
	#  1. fixing the source of the error
	#  2. clearing the error status by writing "1's" to the Raw Status bits
	#
	#If we assume the error was a Line Buffer Integrity Check error, the 
	#following command would clear the error.
    print("\tClear the Line Buffer Integrity Check error")
    tyee.write_crc(REG9008_IntIRQ0RawStatus1_Reg, 0x0008)
    rstatus = tyee.read(REG9008_IntIRQ0RawStatus1_Reg)
    print("\t\tREG[9008] bit 3 (Raw Status) Cleared: 0x%04X" %rstatus)

    #trigger a system initialization
    tyee.write(REG010_InitTrig_Reg, 0x0001)
    tyee.write(REG010_InitTrig_Reg, 0x0000)
    print("\tTyee System Initialization Complete")


def main():
    """
    This is the routine the sample code is run from.
    In general, it's better practice to not run from __main__
    :return: None
    """
    tyee = TyeeClass()
    sense = SenseHat()

    print("Starting Generic IRQ0 Error example...")

    #initialize Tyee
    print("\tInitializing Tyee")
    init_platform(tyee=tyee, sense=sense)
    

    #setup the error checking
    do_errorsetup(tyee=tyee, sense=sense)

    #=====================================================
    #wait for IRQ0 to indicate error has occurred
    #=====================================================

    #do error handling
    do_errorhandling(tyee=tyee, sense=sense)

    print("...Generic IRQ0 Error  example complete")
    sense.clear(BLACK)


if __name__ == "__main__":
    main()
