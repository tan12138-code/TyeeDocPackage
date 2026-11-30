"""
Tyee Register CRC Method 0 Example
Python script for Rpi that demonstrates how to enable Register CRC checking using
method 0 using the S2D13V42 (Tyee) ECC evaluation board.

The script enables Register CRC checking using method 0 (automatic calculation).


(C)SEIKO EPSON CORPORATION 2022. All rights reserved.
---------------------------------------------------------------
 Requires:    - Rpi 3+ or 4
              - SenseHat sensor board
              - S2D13V42 (Tyee) ECC eval board
              - HDMI display capable of displaying the target resolution
              - Total Phase Aardvark SPI Adapter
 demonstrates - Register CRC 
---------------------------------------------------------------
"""

from time import sleep
from sense_hat import SenseHat

from tyee import TyeeClass
from device_regs import REG000_RevCode_Reg, REG002_ProdCode_Reg, \
    REG010_InitTrig_Reg, REG2000_SelfPatGenSel_Reg, \
    REGA000_RegCRCEnable_Reg, REGA002_RegCRCMethod_Reg, REGA004_RegCRCExp_Reg, \
    REGA006_RegCRCRslt_Reg, REG9008_IntIRQ0RawStatus1_Reg, REG9010_IntIRQ0Control1_Reg, \
    REG006_Scratch0_Reg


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
    sense.show_letter("C", text_colour=GRN)

    # Display rev-code and prod-code
    rcode = tyee.read(REG000_RevCode_Reg)
    pcode = tyee.read(REG002_ProdCode_Reg)
    print(f"\tTyee product code: 0x{pcode:04X}     revision code: 0x{rcode:04X}")

    # Configure the Tyee according a predetermined configuration.
    tyee.load_csv(CFG_FILE)


def setup_registerCRC(tyee=None, sense=None):
    """
    Enables the Register CRC
    :param tyee: TyeeClass object for accessing the S2D13V42 (Tyee)
    :param sense: RPi Sense HAT object for accessing the Sense HAT 
    :return:
    """

    #select Register CRC Method 0
    tyee.write_crc(REGA002_RegCRCMethod_Reg, 0x0000)

    #enable Register CRC
    tyee.write_crc(REGA000_RegCRCEnable_Reg, 0x6E5B)


def main():
    """
    This is the routine the sample code is run from.
    In general, it's better practice to not run from __main__
    :return: None
    """
    tyee = TyeeClass()
    sense = SenseHat()

    print("Starting Register CRC example...")

    #initialize Tyee, but don't trigger System Init
    print("\tInitializing Tyee...")
    init_platform(tyee=tyee, sense=sense)

    #set the Register CRC bits to enable
    print("\tEnabling Register CRC Method 0...")
    setup_registerCRC(tyee=tyee, sense=sense)

    #trigger a System Init
    print("\tSystem Initialization Triggered...\n")
    tyee.write_crc(REG010_InitTrig_Reg, 0x0001)
    tyee.write_crc(REG010_InitTrig_Reg, 0x0000)
    sleep(1)

    #for method 0, REG[A004h] Register CRC Expected Register is not used
    #and should return 0
    crcexpvalue = tyee.read(REGA004_RegCRCExp_Reg)
    print(f"\tREG[A004h]: 0x{crcexpvalue:04X} should be 0x0000 for Method 0")

    #read calculated value
    crccalcvalue = tyee.read(REGA006_RegCRCRslt_Reg)
    print(f"\tCalculated Value in REG[A006h]: 0x{crccalcvalue:04X}")

    #read the IRQ0 Raw Status register
    rawstatus = tyee.read(REG9008_IntIRQ0RawStatus1_Reg)
    print(f"\tInterrupt Raw Status in REG[9008h]: 0x{rawstatus:04X}")
    if rawstatus & 0x0004:
        print("\tRegister CRC Error has occurred\n")
    else:
        print("\tRegister CRC Error has not occurred\n")

    #change the value of Scratch Register 0
    #Scratch Register 0 is included in the CRC registers
    print("\tNow change the value of Scratch Register 0")
    print("\tThis should trigger a Register CRC error on the next frame")
    tyee.write_crc(REG006_Scratch0_Reg, 0x0001)
    sleep(1)
    
    #read calculated value
    crccalcvalue = tyee.read(REGA006_RegCRCRslt_Reg)
    print(f"\tCalculated Value in REG[A006h]: 0x{crccalcvalue:04X}")

    #read the IRQ0 Raw Status register
    rawstatus = tyee.read(REG9008_IntIRQ0RawStatus1_Reg)
    print(f"\tInterrupt Raw Status in REG[9008h]: 0x{rawstatus:04X}")
    if rawstatus & 0x0004:
        print("\tRegister CRC Error has occurred\n")
    else:
        print("\tRegister CRC Error has not occurred\n")

    #write scratch register back to 0x0000
    print("\tNow return the original value of Scratch Register 0")
    tyee.write_crc(REG006_Scratch0_Reg, 0x0000)
    sleep(1)
    
    #clear the Register CRC Raw Status interrupt
    print("\tClear the Register CRC Raw Status interrupt")
    tyee.write_crc(REG9008_IntIRQ0RawStatus1_Reg, 0x0004)
    
    #read the IRQ0 Raw Status register
    rawstatus = tyee.read(REG9008_IntIRQ0RawStatus1_Reg)
    print(f"\tInterrupt Raw Status in REG[9008h]: 0x{rawstatus:04X}")
    if rawstatus & 0x0004:
        print("\tRegister CRC Error has occurred\n")
    else:
        print("\tRegister CRC Error has not occurred\n")

    #disable Register CRC
    print("\tDisable the Register CRC check")
    tyee.write_crc(REGA000_RegCRCEnable_Reg, 0xD9A5)
    
    #change the value of Scratch Register 0
    #Scratch Register 0 is included in the CRC registers
    print("\tChange the value of Scratch Register 0")
    print("\tThis should not trigger a Register CRC error")
    tyee.write_crc(REG006_Scratch0_Reg, 0x0001)
    sleep(1)

    #read the IRQ0 Raw Status register
    rawstatus = tyee.read(REG9008_IntIRQ0RawStatus1_Reg)
    print(f"\tREG[9008h]: 0x{rawstatus:04X}")
    if rawstatus & 0x0004:
        print("\tRegister CRC Error has occurred\n")
    else:
        print("\tRegister CRC Error has not occurred\n")

    print("...Register CRC example complete")
    sense.clear(BLACK)


if __name__ == "__main__":
    main()
