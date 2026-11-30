'''
hardware.py
This module contains S2D13V42-specific code for use with the S2D13V42 ECC hardware.
Hardware access is done using the Aardvark SPI/I2C adapter connected to a Raspberry Pi.
All testing was done using SPI mode.
©SEIKO EPSON CORPORATION 2022-2023. All rights reserved.
'''




import array
import csv
import os
import sys
import time
from   aardvark_py import aa_find_devices_ext, aa_open, aa_configure, aa_target_power,\
                          aa_spi_configure, aa_spi_bitrate, aa_spi_master_ss_polarity, aa_spi_write, \
                          AA_PORT_NOT_FREE, AA_CONFIG_SPI_GPIO, AA_TARGET_POWER_NONE, \
                          AA_SPI_BITORDER_MSB, AA_SPI_SS_ACTIVE_LOW




REG0000_REVISION_CODE    = 0x0000  # Revision Code
REG0002_PRODUCT_CODE     = 0x0002  # Product Code
REG000E_SOFT_RESET       = 0x000E  # Software Reset Register
REG0010_TRIGGER          = 0x0010  # System Initialization Trigger Register
REG5000_COEFF_BUF_SELECT = 0x5000  # Polynomial Coefficient Buffer Select Register
REG5002_COEFF_BUF_STATUS = 0x5002  # Polynomial Coefficient Buffer Status Register
REG9012_IRQ1_RAW_STATUS  = 0x9012  # Interrupt IRQ1 Raw Status Register




class Hardware:
    '''
    The Hardware class contains a minimal set of functions to read/write S2D13V42 registers using the Aardvark
    SPI/I2C adapter in SPI mode.  CRC register write sample code is included to demonstrate the correct way to use
    this feature.
    '''




    def read( self, index ):    # Read a single 16-bit value from registers.
        seq_read = 0xA5
        arr_len = 7

        # Set up the data arrays
        ctrl_out = array.array( "B", [0]*arr_len )
        readdata = array.array( "B", [0]*arr_len )

        # Set up the header (data out) for the read
        ctrl_out[0] = seq_read & 0xFF
        ctrl_out[1] = (index>>0) & 0xFF
        ctrl_out[2] = (index>>8) & 0xFF
        ctrl_out[3] = 0x00  # pad bytes
        ctrl_out[4] = 0x00
        ctrl_out[5] = 0x00
        ctrl_out[6] = 0x00

        # Read the register via Aardvark
        aa_spi_write( self.handle, ctrl_out, readdata )

        return (readdata[6]<<8) | readdata[5]




    def write( self, index, value ) -> None:    # Write a 16-bit value to a register.
        seq_write = 0x69
        arr_len = 5

        # readdata is not used by writes but the buffer is required for SPI transfers.
        ctrl_out = array.array( "B", [0]*arr_len )
        readdata = array.array( "B", [0]*arr_len )

        ctrl_out[0] = seq_write & 0xFF
        ctrl_out[1] = index & 0xFF
        ctrl_out[2] = (index>>8) & 0xFF
        ctrl_out[3] = value & 0xFF
        ctrl_out[4] = (value>>8) & 0xFF
        aa_spi_write( self.handle, ctrl_out, readdata )




    def write_crc( self, index, value ) -> None:    # Write a register using CRC to ensure the data is transferred without error.
        seq_write_crc = 0xC3
        arr_len = 7

        # readdata is not used by writes but the buffer is required for SPI transfers.
        readdata = array.array( "B", [0]*arr_len )
        ctrl_out = array.array( "B", [0]*arr_len )

        crcval = 0xFFFF
        crcval = self.calc_crc16( crcval, index )
        crcval = self.calc_crc16( crcval, value )

        ctrl_out[0] = seq_write_crc & 0xFF
        ctrl_out[1] = crcval & 0xFF
        ctrl_out[2] = (crcval>>8) & 0xFF
        ctrl_out[3] = index & 0xFF
        ctrl_out[4] = (index>>8) & 0xFF
        ctrl_out[5] = value & 0xFF
        ctrl_out[6] = (value>>8) & 0xFF

        # NOTE: There is no check to terminate this loop!!!
        #       If there is a transfer error here it may loop forever!
        self.write( REG9012_IRQ1_RAW_STATUS, 0x0002 )      # make sure error flag is clear
        aa_spi_write( self.handle, ctrl_out, readdata )
        readback = self.read( REG9012_IRQ1_RAW_STATUS )
        while (readback&0x2) == 0x2:
            self.write( REG9012_IRQ1_RAW_STATUS, 0x0002 )  # clear error
            aa_spi_write( self.handle, ctrl_out, readdata )
            readback = self.read( REG9012_IRQ1_RAW_STATUS )




    def soft_reset( self ):
        self.write( REG000E_SOFT_RESET, 0x6E5B )
        time.sleep( 0.1 )




    def trigger( self ):
        self.write( REG0010_TRIGGER, 0x0001 )
        self.write( REG0010_TRIGGER, 0x0000 )
        time.sleep( 0.1 )




    def load_csv( self, settings_file=None, suppress_trigger=False ):     # Read the .CSV-formatted register initialization sequence and write the values to registers
        if (settings_file is None) or (os.path.isfile(settings_file) is False):
            exit( f"ERROR: Could not find '{settings_file}' file!" )

        # Open the CSV file and skip over the header
        with open(settings_file,"r",encoding="utf-8") as csvfile:
            csvdata = csv.reader( csvfile, delimiter=",", quotechar="|" )
            next( csvdata )

            # Write the registers
            did_trigger = False
            for row in csvdata:
                if row[0] == "END":
                    break
                reg = int(row[0],base=16)
                val = int(row[1],base=16)
                if reg == REG0010_TRIGGER:
                    if suppress_trigger:
                        continue
                    did_trigger = True
                if reg >= 0xF000:
                    continue
                self.write_crc( reg, val )

            if did_trigger:
                time.sleep( 0.5 )




    def calc_crc16( self, crc, new, bits=16 ):
        '''
        The routine returns the CRC for one 16-bit (or fewer)
        :param crc: Starting, or CRC seed, value.
        :param new: Value to add to the 'running' CRC calculation
        :param bits: Number of bits of new to consider in the CRC calculation
        :return: The new CRC value.
        '''
        crc16 = [
            0x0000, 0x8005, 0x800F, 0x000A, 0x801B, 0x001E, 0x0014, 0x8011,
            0x8033, 0x0036, 0x003C, 0x8039, 0x0028, 0x802D, 0x8027, 0x0022,
            0x8063, 0x0066, 0x006C, 0x8069, 0x0078, 0x807D, 0x8077, 0x0072,
            0x0050, 0x8055, 0x805F, 0x005A, 0x804B, 0x004E, 0x0044, 0x8041,
            0x80C3, 0x00C6, 0x00CC, 0x80C9, 0x00D8, 0x80DD, 0x80D7, 0x00D2,
            0x00F0, 0x80F5, 0x80FF, 0x00FA, 0x80EB, 0x00EE, 0x00E4, 0x80E1,
            0x00A0, 0x80A5, 0x80AF, 0x00AA, 0x80BB, 0x00BE, 0x00B4, 0x80B1,
            0x8093, 0x0096, 0x009C, 0x8099, 0x0088, 0x808D, 0x8087, 0x0082,
            0x8183, 0x0186, 0x018C, 0x8189, 0x0198, 0x819D, 0x8197, 0x0192,
            0x01B0, 0x81B5, 0x81BF, 0x01BA, 0x81AB, 0x01AE, 0x01A4, 0x81A1,
            0x01E0, 0x81E5, 0x81EF, 0x01EA, 0x81FB, 0x01FE, 0x01F4, 0x81F1,
            0x81D3, 0x01D6, 0x01DC, 0x81D9, 0x01C8, 0x81CD, 0x81C7, 0x01C2,
            0x0140, 0x8145, 0x814F, 0x014A, 0x815B, 0x015E, 0x0154, 0x8151,
            0x8173, 0x0176, 0x017C, 0x8179, 0x0168, 0x816D, 0x8167, 0x0162,
            0x8123, 0x0126, 0x012C, 0x8129, 0x0138, 0x813D, 0x8137, 0x0132,
            0x0110, 0x8115, 0x811F, 0x011A, 0x810B, 0x010E, 0x0104, 0x8101,
            0x8303, 0x0306, 0x030C, 0x8309, 0x0318, 0x831D, 0x8317, 0x0312,
            0x0330, 0x8335, 0x833F, 0x033A, 0x832B, 0x032E, 0x0324, 0x8321,
            0x0360, 0x8365, 0x836F, 0x036A, 0x837B, 0x037E, 0x0374, 0x8371,
            0x8353, 0x0356, 0x035C, 0x8359, 0x0348, 0x834D, 0x8347, 0x0342,
            0x03C0, 0x83C5, 0x83CF, 0x03CA, 0x83DB, 0x03DE, 0x03D4, 0x83D1,
            0x83F3, 0x03F6, 0x03FC, 0x83F9, 0x03E8, 0x83ED, 0x83E7, 0x03E2,
            0x83A3, 0x03A6, 0x03AC, 0x83A9, 0x03B8, 0x83BD, 0x83B7, 0x03B2,
            0x0390, 0x8395, 0x839F, 0x039A, 0x838B, 0x038E, 0x0384, 0x8381,
            0x0280, 0x8285, 0x828F, 0x028A, 0x829B, 0x029E, 0x0294, 0x8291,
            0x82B3, 0x02B6, 0x02BC, 0x82B9, 0x02A8, 0x82AD, 0x82A7, 0x02A2,
            0x82E3, 0x02E6, 0x02EC, 0x82E9, 0x02F8, 0x82FD, 0x82F7, 0x02F2,
            0x02D0, 0x82D5, 0x82DF, 0x02DA, 0x82CB, 0x02CE, 0x02C4, 0x82C1,
            0x8243, 0x0246, 0x024C, 0x8249, 0x0258, 0x825D, 0x8257, 0x0252,
            0x0270, 0x8275, 0x827F, 0x027A, 0x826B, 0x026E, 0x0264, 0x8261,
            0x0220, 0x8225, 0x822F, 0x022A, 0x823B, 0x023E, 0x0234, 0x8231,
            0x8213, 0x0216, 0x021C, 0x8219, 0x0208, 0x820D, 0x8207, 0x0202
        ]

        rem = bits & (8-1)
        if rem != 0:
            bits = bits - rem
            crc = (crc<<rem) ^ crc16[ (crc>>(16-rem)) ^ ((new>>bits)&((1<<rem)-1)) ]
            crc = crc & 0xFFFF
        while bits != 0:
            bits = bits - 8
            crc = (crc<<8) ^ crc16[ (crc>>8) ^ ((new>>bits)&0xFF) ]
            crc = crc & 0xFFFF
        return crc




    def is_connected( self ) -> bool:
        return self.__connected



    def __init__( self ):
        self.__connected = False

        # Find all the attached devices
        (num,ports,unique_ids) = aa_find_devices_ext( 16, 16 )
        if num > 0:
            # Print the information on each device
            for i in range(num):
                port = ports[i]
                uid = unique_ids[i]

            # Determine if the device is in-use
            if port & AA_PORT_NOT_FREE:
                # Display device port number, in-use status, and serial number
                print( f"ERROR: S2D13V42 is already in-use on port {port}. (uid:{uid // 1_000_000:4}-{uid % 1_000_000:6})" )
            else:
                self.handle = aa_open( port )
                if self.handle < 0:
                    print( f"ERROR: Unable to open Aardvark device on port {self.handle}" )
                else:
                    # Init Aardvark SPI Settings
                    aa_configure( self.handle, AA_CONFIG_SPI_GPIO )
                    aa_target_power( self.handle, AA_TARGET_POWER_NONE )
                    aa_spi_configure( self.handle, polarity=0, phase=0, bitorder=AA_SPI_BITORDER_MSB )
                    aa_spi_bitrate( self.handle, 1000 )
                    aa_spi_master_ss_polarity( self.handle, AA_SPI_SS_ACTIVE_LOW )

                    # Verify we can communicate with S2D13V42
                    revision_code = self.read( REG0000_REVISION_CODE )
                    product_code  = self.read( REG0002_PRODUCT_CODE )
                    if product_code==0x0065 and revision_code==0x0000:
                        self.__connected = True
                    else:
                        print( f"ERROR: Unable to communicate with S2D13V42 (REG[0000h]={revision_code:04X}h,REG[0000h]={product_code:04X}h)." )
        else:
            exit( "ERROR: No S2D13V42 was found." )



