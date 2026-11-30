====================================================================================================
S2D13V42 CALIBRATION EXAMPLES
README NOTES
===================================================================================================


To get started, please follow the guide in S2D13V42_Calibration_Examples.pdf.


====================================================================================================


Revision History

  V1.6 (Aug 07, 2025)
  - changed the coefficient generation to support 2nd, 3rd, and 4th order polynomials
  - introduced range checking to ensure that generated coefficients are supported by the S2D13V42 registers

  V1.5.1 (Nov 20, 2023)
  - Fixed version typo on the last page of S2D13V42_Calibration_Examples.pdf.

  V1.5 (Nov 17, 2023)
  - manual_calibration.py now has a text-based UI so that the user can adjust the order of the active list of transforms.
  - manual_calibration_setup.py: most transforms have now swapped directions of min and max values.
  - The active list of transforms are now saved into baseline_settings.ini instead of current_factors.ini.
  - baseline_init_sequence.csv: OpenLDI Rx and Tx Formats are now set to JEIDA.
  - baseline_settings.ini: vertical back porch value was changed.
  - core_functions.py: default step percentage was adjusted so that using the + and - keys would cause smaller steps.

  V1.4 (Sep 8, 2023)
  - Support for calibrating only an ODR subregion on the output display.
  - The ODR is the area that is reflected by mirror to windshield, the rest does not reach.
  - All scripts have been changed to use baseline_settings.ini, which eliminates most parameters.
  - Settings now conatain ODR dimensions (Tyee doesn't support ODR, but the scripts simulate it).
  - Because of ODR, generate_calibration_image.py produces coefficients needed to show calibration images

  V1.3 (May 11, 2023)
  - Updated S2D13V42_Calibration_Examples.pdf.
  - generate_calibration_image.py will now also create an image without dots.
  - Fixed a bug in generate_forward_map.py where scale wasn't reported properly.
  - Cleaned up some values in baseline_init_sequence.csv.
  - Other minor bug fixes.

  V1.2 (April 5, 2023)
  - Updated Revision History of README.txt.

  V1.1 (April 3, 2023)
  - Updated S2D13V42_Calibration_Examples.pdf with a proper document number.

  V1.0 (March 30, 2023)
  - Initial Release.


====================================================================================================
