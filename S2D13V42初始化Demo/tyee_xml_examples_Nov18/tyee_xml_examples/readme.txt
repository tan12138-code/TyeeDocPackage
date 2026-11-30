========================
Tyee XML Example Files
========================

These XML files are created to be used in Total Phase's Control Center.
Control Center is used to send Batch XML commands to an Aardvark connected
to a S2D13V42 (Tyee) Evaluation Board.

For consistency, examples 1-8 are configured for:
	- input display resolution: 1280x720
	- output display resolution: 1280x720
	- IDR resolution: 1280x720
For other configurations, please contact your Epson representative.

An example 1280x720 image file is provided as a reference "bg_sample_1280x720.jpg". When this image is input to the Tyee Evaluation Board, the positioning of the display elements will be as programmed in the .xml examples. If a different image will be used, the settings may require modification.
NOTE: The HDMI input settings must match the initialization settings expected by Tyee. If other
settings are used, please contact your Epson representative for more information.

The following files provide an example of various Tyee use cases and functionality.
1_tyee_register_sequential_write_example.xml
This example demonstrates register writes for Tyee.
	- single writes
	- sequential writes
	- single writes with CRC
	- sequential writes with CRC

2_tyee_register_sequential_read_example.xml
This example demonstrates register reads for Tyee.
	- single reads
	- sequential reads

3a_tyee_initialization_example_1280x720.xml
This example initializes Tyee using a basic initialization sequence, then triggers a
a system initialization and enters IDLE mode.

3b_tyee_initialization_nosysinit_example_1280x720.xml
This example initializes Tyee using a basic initialization sequence but does not trigger
a system initialization and remains in INITIALIZATION mode.

3c_tyee_initialization_triggersysinit_example_1280x720.xml
This example ONLY triggers a system initialization and moves Tyee from INITIALIZATION Mode
to IDLE mode.

4a_tyee_calibrationdotpattern_example_1280x720.xml
This example displays the Calibration Dot Pattern at initialization
by setting REG[2000h] Self-Test Pattern Register

4b_tyee_orientationpattern_example_1280x720.xml
This example displays the Orientation Pattern at initialization
by setting REG[2000h] Self-Test Pattern Register

5_register_CRC_check_example.xml
This example demonstrates how to enable Register CRC checking using
method 0 (automatic calculation) using Tyee.

6_tyee_localtransform_example_1280x720.xml
This example demonstrates local transforms and switches between Buffer 0/1 to 
demonstrate the capability of Tyee.
Uses:
	- Double Buffers
	- CRC Check Enabled
	- Non-AR Regions Enabled

7_tyee_globaltransform_example_1280x720.xml
This example demonstrates global transforms and switches between Buffer 0/1 to 
demonstrate the capability of Tyee.
Uses:
	- Double Buffers
	- CRC Check Enabled

8_tyee_warppolynomial_example_1280x720.xml
This example loads warp polynomials and switches between Buffer 0/1 to 
demonstrate the warping ability of Tyee.
Uses:
	- Double Buffers
	- CRC Check Enabled

9a_tyee_generalerrorhandling_example.xml
This example demonstrates the general process for enabling and handling IRQ0 errors.

9b_tyee_clkistop_example.xml
This example demonstrates the method to setup and handle a CLKI Stop Error.

9c_tyee_dlllocktimeout_example.xml
This example demonstrates the method to setup and handle an OpenLDI Rx DLL Lock Timeout Error .

9d_tyee_rxclockstop_example.xml
This example demonstrates the method to setup and handle an OpenLDI Rx Clock Stop Detection Error.

9e_tyee_inputfreezedetection_example.xml
This example demonstrates the method to setup and handle an Input Image Freeze Detection error.

9f_tyee_inputresolution_example.xml
This example demonstrates the method to setup and handle aan Input Resolution Mismatch error.

9g_tyee_outputfreezedetection_example.xml
This example demonstrates the method to setup and handle an Output Image Freeze Detection error.

9h_tyee_blindingdetection_example.xml
This example demonstrates the method to setup and handle an Input Blinding Detection error.

9i_tyee_inputvsynctimeout_example.xml
This example demonstrates the method to setup and handle an Input Vertical Sync Timeout Check error.

9j_tyee_outputvsynchsynctimeout_example.xml
This example demonstrates the method to setup and handle an Output Vertical/Horizontal Sync Timeout Check error.


