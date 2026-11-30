===========================
Tyee Python Example Scripts
v1.0 - November 18, 2022
===========================

The python scripts in this package are designed to demonstrate how some common functions
can be done using the S2D13V42 (Tyee). The scripts are designed to be used with the
"tyeesample" package avaiable for use with the Raspberry Pi. The tyeesample requirments
are:
	- Rpi 3+ or 4
	- SenseHat sensor board
	- S2D13V42 (Tyee) ECC eval board
	- HDMI display capable of displaying the target resolution
	- Total Phase Aardvark SPI Adapter


For consistency, all examples are configured for:
	- input display resolution: 1280x720
	- output display resolution: 1280x720
	- IDR resolution: 1280x720
For other configurations, please contact your Epson representative.


Installation
------------
Unzip the tyee_python_examples package into the same folder as tyeesample.


Script Descriptions
-------------------
The following scripts provide an example of various Tyee use cases and functionality.

1a_tyee_initialization_example_1280x720.py
This example initializes Tyee using a basic initialization sequence, then triggers a
a system initialization and enters IDLE mode.

1b_tyee_initialization_nosysinit_example_1280x720.py
This example initializes Tyee using a basic initialization sequence but does not trigger
a system initialization and remains in INITIALIZATION mode.

1c_tyee_initialization_triggersysinit_example_1280x720.py
This example ONLY triggers a system initialization and moves Tyee from INITIALIZATION Mode
to IDLE mode.

2a_tyee_calibrationdotpattern_example_1280x720.py
This example displays the Calibration Dot Pattern at initialization
by setting the REG[2000h] Self-Test Pattern Register.
Note: The Pattern Generator select bits in REG[2000h] must be set while in INIT mode
      (before System Init is Triggered using REG[0010h]).

2b_tyee_orientationpattern_example_1280x720.py
This example displays the Orientation Pattern at initialization
by setting the REG[2000h] Self-Test Pattern Register
Note: The Pattern Generator select bits in REG[2000h] must be set while in INIT mode
      (before System Init is Triggered using REG[0010h]).

3_tyee_registerCRCmethod0_example_1280x720.py
This example demonstrates how to enable Register CRC checking using
method 0 (automatic calculation) using Tyee.

4a_tyee_localtransform_example_1280x720.py
This example demonstrates local transforms and switches between Buffer 0/1 to 
demonstrate the capability of Tyee. For this example, one buffer is loaded with
"un-transformed" values and one buffer is loaded with "transformed" values. Swapping
between the buffers shows the effect of the transform.
Uses:
	- Double Buffering
	- CRC Check is enabled
	- Non-AR Regions

4b_tyee_localtransform_example_1280x720.py
This example demonstrates local transforms and switches between Buffer 0/1 to 
demonstrate the capability of Tyee. In this example each successive transform
is alternated between the double buffers to achieve a movement effect.
Uses:
	- Double Buffering
	- CRC Check is enabled
	- Non-AR Regions
	
5_tyee_globaltransform_example_1280x720.py
This example demonstrates global transforms and switches between Buffer 0/1 to 
demonstrate the capability of Tyee. For this example, one buffer is loaded with
"un-transformed" values and one buffer is loaded with "transformed" values. Swapping
between the buffers shows the effect of the transform.
Uses:
	- Double Buffering
	- CRC Check is Enabled

6_tyee_warppolynomial_example_1280x720.py
This example loads warp polynomials and switches between Buffer 0/1 to 
demonstrate the warping ability of Tyee. For this example, one buffer is loaded with
"un-warped" values and one buffer is loaded with "warped" values. Swapping
between the buffers shows the warping effect.
Uses:
	- Double Buffers
	- CRC Check Enabled

7_tyee_blindingdetection_example_1280x720.py
This example demonstrates Blinding Detection. For this example, the method to setup and handle a blinding detection error is shown. The script shows a "good" image, then shows a "bad" image which triggers the error.

8_tyee_generalerrorhandling_example_1280x720.py
This example demonstrates the general process for enabling and handling IRQ0 errors.


tyee_show_image_1280x720.py
Simple python utility script for Rpi that displays an image using the S2D13V42 (Tyee)
ECC evaluation board.

tyee_checkIRQs.py
Simple python utility script for Rpi that displays the current IRQ status values using
the S2D13V42 (Tyee) ECC evaluation board.


===========================
Revision History
v1.0 - November 18, 2022 - initial release

===========================
