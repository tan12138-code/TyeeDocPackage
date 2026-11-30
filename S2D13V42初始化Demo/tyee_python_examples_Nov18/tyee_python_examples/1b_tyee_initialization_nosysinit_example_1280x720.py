"""
tyee_init_nosysinit.py - A bare-bones example of how to prepare the Tyee for use.

NOTE: This script leaves Tyee in Initialization Mode

This sample code was created for, and run on, RPi 4 using a Total Phase
Aardvark SPI adapter but can be easily adapted for any other platform.

(C)SEIKO EPSON CORPORATION 2022. All rights reserved.

---------------------------------------------------------------
Requires:   - Rpi 3+ or 4
            - Epson Tyee Eval board
            - HDMI display capable of displaying the target resolution
            - Total Phase Aardvark SPI Adapter
---------------------------------------------------------------
"""
from tyee import TyeeClass
from device_regs import REG000_RevCode_Reg, REG002_ProdCode_Reg

# Tyee configuration file in .CSV format
CFG_FILE = "/home/pi/tyeesample/tyee_sample_settings_nosysinit_1280x720.csv"


def main():
    """
    This is the routine the sample code is run from.
    In general, it's better practice to not run from __main__
    :return: None
    """
    tyee = TyeeClass()

    # Display prod-code and rev-code
    rcode = tyee.read(REG000_RevCode_Reg)
    pcode = tyee.read(REG002_ProdCode_Reg)
    print(f"Tyee product code: 0x{pcode:04X}     revision code: 0x{rcode:04X}")

    tyee.load_csv(CFG_FILE)
    print("Tyee Initialization Complete")
    print("Tyee still in initialization mode")


if __name__ == "__main__":
    main()
