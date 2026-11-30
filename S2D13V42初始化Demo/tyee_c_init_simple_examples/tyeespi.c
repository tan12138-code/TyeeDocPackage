/*
 * tyeespi.c
 *
 *  Created on: 2022-1-13
 *      Author: ECCnorman
 */

#include "tyeespi.h"

#include "c17_spia.h"

#if 0 // For test with input 1280*640
TYEE_REG tyeeInitRegisterTable[]=
{
		//# REGISTER SEQUENCE - REGISTER(16)	VALUE(10)	MASK(16)	NAME
		{1, 0x0006,	0x0000,	0xFFFF},//	Scratch 0 Register
		{1, 0x0008,	0x0000,	0xFFFF},//	Scratch 1 Register
		{1, 0x000A,	0x0000,	0xFFFF},//	Scratch 2 Register
		{1, 0x000C,	0x0000,	0xFFFF},//	Scratch 3 Register
		{1, 0x0014,	0x0016,	0xFFFF},//	PLL Lock Time Register
		{1, 0x0016,	0x0276,	0xFFFF},//	DLL Lock Time Register
		{1, 0x0018,	0x0020,	0xFFFF},//	Rx Clock Detect Timeout Register
		{1, 0x001A,	0x0A4D,	0xFFFF},//	Input Vertical Sync Watchdog Register
		{1, 0x001C,	0x0A4D,	0xFFFF},//	Output Vertical Sync Watchdog Register
		{1, 0x001E,	0x1FFF,	0xFFFF},//	Output Horizontal Sync Watchdog Register
		{1, 0x1000,	0x0001,	0xFFFF},//	Clock Configuration Register
		{1, 0x1002,	0x0000,	0xFFFF},//	PLL Configuration Register 0
		{1, 0x1004,	0x0708,	0xFFFF},//	PLL Configuration Register 1
		{1, 0x1006,	0x1039,	0xFFFF},//	PLL Configuration Register 2
		{1, 0x100A,	0x0290,	0xFFFF},//	Spread Spectrum Clock Generator Configuration Register 0
		{1, 0x100C,	0x0290,	0xFFFF},//	Spread Spectrum Clock Generator Configuration Register 1
		{1, 0x2000,	0x0000,	0xFFFF},//	Self Test Pattern Register
		{1, 0x2002,	0x0500,	0xFFFF},//	Input Active Display Width Register
		{1, 0x2004,	0x0280,	0xFFFF},//	Input Active Display Height Register
		{1, 0x2006,	0x0004,	0xFFFF},//	Input Polarity Register
		{1, 0x2008,	0x0500,	0xFFFF},//	Input Data Region Width Register
		{1, 0x200A,	0x0280,	0xFFFF},//	Input Data Region Height Register
		{1, 0x200C,	0x0000,	0xFFFF},//	Input Data Region X Start Position Register
		{1, 0x200E,	0x0000,	0xFFFF},//	Input Data Region Y Start Position Register
		{1, 0x2010,	0x000C,	0xFFFF},//	OpenLDI Receiver Configuration Register
		{1, 0x2012,	0x0001,	0xFFFF},//	OpenLDI Receiver DLL Config Register
		{1, 0x3000,	0x0500,	0xFFFF},//	Output Active Width Register
		{1, 0x3002,	0x0280,	0xFFFF},//	Output Active Height Register
		{1, 0x3004,	0x055E,	0xFFFF},//	Output Horizontal Total Register
		{1, 0x3006,	0x0032,	0xFFFF},//	Output Horizontal Active Display Start Position Register
		{1, 0x3008,	0x000A,	0xFFFF},//	Output Horizontal Sync Width Register
		{1, 0x300A,	0x0000,	0xFFFF},//	Output Horizontal Sync Start Position Register
		{1, 0x300C,	0x028A,	0xFFFF},//	Output Vertical Total Register
		{1, 0x300E,	0x0006,	0xFFFF},//	Output Vertical Active Display Start Position Register
		{1, 0x3010,	0x0002,	0xFFFF},//	Output Vertical Sync Width Register
		{1, 0x3012,	0x0000,	0xFFFF},//	Output Vertical Sync Start Position Register
		{1, 0x3014,	0x0004,	0xFFFF},//	Output Polarity Register
		{1, 0x3016,	0x0000,	0xFFFF},//	Input/Output Sync Register
		{1, 0x3018,	0x0000,	0xFFFF},//	Input/Output Sync Horizontal Delay Register
		{1, 0x301A,	0x0004,	0xFFFF},//	Input/Output Sync Vertical Delay Register
		{1, 0x301C,	0x0000,	0xFFFF},//	Display Blank Register
		{1, 0x301E,	0xFFFF,	0xFFFF},//	Display Blank Color 0 Register
		{1, 0x3020,	0x0000,	0xFFFF},//	Display Blank Color 1 Register
		{1, 0x3022,	0x0010,	0xFFFF},//	OpenLDI Transmitter Configuration Register 0
		{1, 0x3024,	0x1440,	0xFFFF},//	OpenLDI Transmitter Configuration Register 1
		{1, 0x4000,	0x0000,	0xFFFF},//	Invalid Color 1 Register
		{1, 0x4002,	0x00FF,	0xFFFF},//	Invalid Color 2 Register
		{1, 0x4004,	0x0003,	0xFFFF},//	Interpolation Type Register
		{1, 0x4006,	0x0003,	0xFFFF},//	Output Line Delay Register
		{1, 0x4008,	0x0000,	0xFFFF},//	Non-AR Region 0 X Start Register
		{1, 0x400A,	0x0000,	0xFFFF},//	Non-AR Region 0 Y Start Register
		{1, 0x400C,	0x0000,	0xFFFF},//	Non-AR Region 0 Width Register
		{1, 0x400E,	0x0000,	0xFFFF},//	Non-AR Region 0 Height Register
		{1, 0x4010,	0x0000,	0xFFFF},//	Non-AR Region 1 X Start Register
		{1, 0x4012,	0x0000,	0xFFFF},//	Non-AR Region 1 Y Start Register
		{1, 0x4014,	0x0000,	0xFFFF},//	Non-AR Region 1 Width Register
		{1, 0x4016,	0x0000,	0xFFFF},//	Non-AR Region 1 Height Register
		{1, 0x5000,	0xD9A5,	0xFFFF},//	Polynominal Coefficient Buffer Select Register
		{1, 0x5004,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A0 Register 0
		{1, 0x5006,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A0 Register 1
		{1, 0x5008,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A1 Register 0
		{1, 0x500A,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A1 Register 1
		{1, 0x500C,	0x8000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A2 Register 0
		{1, 0x500E,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A2 Register 1
		{1, 0x5010,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A3 Register 0
		{1, 0x5012,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A3 Register 1
		{1, 0x5014,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A4 Register 0
		{1, 0x5016,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A4 Register 1
		{1, 0x5018,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A5 Register 0
		{1, 0x501A,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A5 Register 1
		{1, 0x501C,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A6 Register 0
		{1, 0x501E,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A6 Register 1
		{1, 0x5020,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A7 Register 0
		{1, 0x5022,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A7 Register 1
		{1, 0x5024,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A8 Register 0
		{1, 0x5026,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A8 Register 1
		{1, 0x5028,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A9 Register 0
		{1, 0x502A,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A9 Register 1
		{1, 0x502C,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A10 Register 0
		{1, 0x502E,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A10 Register 1
		{1, 0x5030,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A11 Register 0
		{1, 0x5032,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A11 Register 1
		{1, 0x5034,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A12 Register 0
		{1, 0x5036,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A12 Register 1
		{1, 0x5038,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A13 Register 0
		{1, 0x503A,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A13 Register 1
		{1, 0x503C,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A14 Register 0
		{1, 0x503E,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A14 Register 1
		{1, 0x5040,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B0 Register 0
		{1, 0x5042,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B0 Register 1
		{1, 0x5044,	0x8000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B1 Register 0
		{1, 0x5046,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B1 Register 1
		{1, 0x5048,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B2 Register 0
		{1, 0x504A,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B2 Register 1
		{1, 0x504C,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B3 Register 0
		{1, 0x504E,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B3 Register 1
		{1, 0x5050,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B4 Register 0
		{1, 0x5052,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B4 Register 1
		{1, 0x5054,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B5 Register 0
		{1, 0x5056,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B5 Register 1
		{1, 0x5058,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B6 Register 0
		{1, 0x505A,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B6 Register 1
		{1, 0x505C,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B7 Register 0
		{1, 0x505E,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B7 Register 1
		{1, 0x5060,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B8 Register 0
		{1, 0x5062,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B8 Register 1
		{1, 0x5064,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B9 Register 0
		{1, 0x5066,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B9 Register 1
		{1, 0x5068,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B10 Register 0
		{1, 0x506A,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B10 Register 1
		{1, 0x506C,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B11 Register 0
		{1, 0x506E,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B11 Register 1
		{1, 0x5070,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B12 Register 0
		{1, 0x5072,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B12 Register 1
		{1, 0x5074,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B13 Register 0
		{1, 0x5076,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B13 Register 1
		{1, 0x5078,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B14 Register 0
		{1, 0x507A,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B14 Register 1
		{1, 0x6000,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A0 Register 0
		{1, 0x6002,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A0 Register 1
		{1, 0x6004,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A1 Register 0
		{1, 0x6006,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A1 Register 1
		{1, 0x6008,	0x8000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A2 Register 0
		{1, 0x600A,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A2 Register 1
		{1, 0x600C,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A3 Register 0
		{1, 0x600E,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A3 Register 1
		{1, 0x6010,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A4 Register 0
		{1, 0x6012,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A4 Register 1
		{1, 0x6014,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A5 Register 0
		{1, 0x6016,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A5 Register 1
		{1, 0x6018,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A6 Register 0
		{1, 0x601A,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A6 Register 1
		{1, 0x601C,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A7 Register 0
		{1, 0x601E,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A7 Register 1
		{1, 0x6020,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A8 Register 0
		{1, 0x6022,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A8 Register 1
		{1, 0x6024,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A9 Register 0
		{1, 0x6026,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A9 Register 1
		{1, 0x6028,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A10 Register 0
		{1, 0x602A,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A10 Register 1
		{1, 0x602C,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A11 Register 0
		{1, 0x602E,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A11 Register 1
		{1, 0x6030,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A12 Register 0
		{1, 0x6032,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A12 Register 1
		{1, 0x6034,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A13 Register 0
		{1, 0x6036,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A13 Register 1
		{1, 0x6038,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A14 Register 0
		{1, 0x603A,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A14 Register 1
		{1, 0x603C,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B0 Register 0
		{1, 0x603E,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B0 Register 1
		{1, 0x6040,	0x8000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B1 Register 0
		{1, 0x6042,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B1 Register 1
		{1, 0x6044,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B2 Register 0
		{1, 0x6046,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B2 Register 1
		{1, 0x6048,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B3 Register 0
		{1, 0x604A,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B3 Register 1
		{1, 0x604C,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B4 Register 0
		{1, 0x604E,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B4 Register 1
		{1, 0x6050,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B5 Register 0
		{1, 0x6052,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B5 Register 1
		{1, 0x6054,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B6 Register 0
		{1, 0x6056,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B6 Register 1
		{1, 0x6058,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B7 Register 0
		{1, 0x605A,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B7 Register 1
		{1, 0x605C,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B8 Register 0
		{1, 0x605E,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B8 Register 1
		{1, 0x6060,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B9 Register 0
		{1, 0x6062,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B9 Register 1
		{1, 0x6064,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B10 Register 0
		{1, 0x6066,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B10 Register 1
		{1, 0x6068,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B11 Register 0
		{1, 0x606A,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B11 Register 1
		{1, 0x606C,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B12 Register 0
		{1, 0x606E,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B12 Register 1
		{1, 0x6070,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B13 Register 0
		{1, 0x6072,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B13 Register 1
		{1, 0x6074,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B14 Register 0
		{1, 0x6076,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B14 Register 1
		{1, 0x7000,	0xD9A5,	0xFFFF},//	Global Transform Coefficient Buffer Select Register
		{1, 0x7004,	0x8000,	0xFFFF},//	Global Transform Coefficient Buffer 0 A11 Register 0
		{1, 0x7006,	0x0000,	0xFFFF},//	Global Transform Coefficient Buffer 0 A11 Register 1
		{1, 0x7008,	0x0000,	0xFFFF},//	Global Transform Coefficient Buffer 0 A12 Register
		{1, 0x700A,	0x0000,	0xFFFF},//	Global Transform Coefficient Buffer 0 A13 Register
		{1, 0x700C,	0x0000,	0xFFFF},//	Global Transform Coefficient Buffer 0 A21 Register
		{1, 0x700E,	0x8000,	0xFFFF},//	Global Transform Coefficient Buffer 0 A22 Register 0
		{1, 0x7010,	0x0000,	0xFFFF},//	Global Transform Coefficient Buffer 0 A22 Register 1
		{1, 0x7012,	0x0000,	0xFFFF},//	Global Transform Coefficient Buffer 0 A23 Register
		{1, 0x7014,	0x8000,	0xFFFF},//	Global Transform Coefficient Buffer 1 A11 Register 0
		{1, 0x7016,	0x0000,	0xFFFF},//	Global Transform Coefficient Buffer 1 A11 Register 1
		{1, 0x7018,	0x0000,	0xFFFF},//	Global Transform Coefficient Buffer 1 A12 Register
		{1, 0x701A,	0x0000,	0xFFFF},//	Global Transform Coefficient Buffer 1 A13 Register
		{1, 0x701C,	0x0000,	0xFFFF},//	Global Transform Coefficient Buffer 1 A21 Register
		{1, 0x701E,	0x8000,	0xFFFF},//	Global Transform Coefficient Buffer 1 A22 Register 0
		{1, 0x7020,	0x0000,	0xFFFF},//	Global Transform Coefficient Buffer 1 A22 Register 1
		{1, 0x7022,	0x0000,	0xFFFF},//	Global Transform Coefficient Buffer 1 A23 Register
		{1, 0x7024,	0x0000,	0xFFFF},//	Global Transform Coefficient CRC Register
		{1, 0x7026,	0x7E8D,	0xFFFF},//	Global Transform Coefficient Buffer 0 CRC Register
		{1, 0x7028,	0x7E8D,	0xFFFF},//	Global Transform Coefficient Buffer 1 CRC Register
		{1, 0x702A,	0x0000,	0xFFFF},//	Global Transform Matrix Calculated CRC Register
		{1, 0x8000,	0xD9A5,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer Select Register
		{1, 0x8004,	0x8000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A11 Register 0
		{1, 0x8006,	0x0000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A11 Register 1
		{1, 0x8008,	0x0000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A12 Register
		{1, 0x800A,	0x0000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A13 Register
		{1, 0x800C,	0x0000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A21 Register
		{1, 0x800E,	0x8000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A22 Register 0
		{1, 0x8010,	0x0000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A22 Register 1
		{1, 0x8012,	0x0000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A23 Register
		{1, 0x8014,	0x8000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A11 Register 0
		{1, 0x8016,	0x0000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A11 Register 1
		{1, 0x8018,	0x0000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A12 Register
		{1, 0x801A,	0x0000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A13 Register
		{1, 0x801C,	0x0000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A21 Register
		{1, 0x801E,	0x8000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A22 Register 0
		{1, 0x8020,	0x0000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A22 Register 1
		{1, 0x8022,	0x0000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A23 Register
		{1, 0x8026,	0x0000,	0xFFFF},//	Warp Local Transform Update Register
		{1, 0x8028,	0x0000,	0xFFFF},//	Warp Local Transform Coefficient CRC Register
		{1, 0x802A,	0x7E8D,	0xFFFF},//	Warp Local Transform Coefficient Buffer 0 CRC Register
		{1, 0x802C,	0x7E8D,	0xFFFF},//	Warp Local Transform Coefficient Buffer 1 CRC Register
		{1, 0x802E,	0x0000,	0xFFFF},//	Warp Local Transform Coefficient Calculated CRC Register
		{1, 0x9000,	0x0000,	0xFFFF},//	GPIO Configuration Register
		{1, 0x9002,	0x0000,	0xFFFF},//	GPIO Output Control Register
		{1, 0x900E,	0x0000,	0xFFFF},//	Interrupt IRQ 0 Control Register 0
		{1, 0x9010,	0x0000,	0xFFFF},//	Interrupt IRQ 0 Control Register 1
		{1, 0x9014,	0x0000,	0xFFFF},//	Error Blank Control 0 Register
		{1, 0x9016,	0x0000,	0xFFFF},//	Error Blank Control 1 Register
		{1, 0x9018,	0x0000,	0xFFFF},//	Blinding Detection Enable Register
		{1, 0x901A,	0x1326,	0xFFFF},//	Blinding Detection Coefficient Register 0
		{1, 0x901C,	0x0007,	0xFFFF},//	Blinding Detection Coefficient Register 1
		{1, 0x901E,	0x0000,	0xFFFF},//	Blinding Threshold 1 Register 0
		{1, 0x9020,	0x0000,	0xFFFF},//	Blinding Threshold 1 Register 1
		{1, 0x9022,	0x0000,	0xFFFF},//	Blinding Threshold 2 Register 0
		{1, 0x9024,	0x0000,	0xFFFF},//	Blinding Threshold 2 Register 1
		{1, 0x9026,	0x0000,	0xFFFF},//	Blinding Threshold Register
		{1, 0x902C,	0x0001,	0xFFFF},//	TBLEN Configuration Register
		{1, 0x902E,	0x0000,	0xFFFF},//	TBLEN Trigger and Status Register
		{1, 0xA000,	0xD9A5,	0xFFFF},//	Register CRC Enable Register
		{1, 0xA002,	0x0000,	0xFFFF},//	Register CRC Method Register
		{1, 0xA004,	0xB2BE,	0xFFFF},//	Register CRC Expected Register
		{1, 0xA008,	0x0000,	0xFFFF},//	Input Video Data CRC Enable Register
		{1, 0xA00A,	0x0230,	0xFFFF},//	Input Video CRC Region Width Register
		{1, 0xA00C,	0x0118,	0xFFFF},//	Input Video CRC Region Height Register
		{1, 0xA00E,	0x0000,	0xFFFF},//	Input Video CRC Region X Start Position Register
		{1, 0xA010,	0x0000,	0xFFFF},//	Input Video CRC Region Y Start Position Register
		{1, 0xA012,	0x017C,	0xFFFF},//	Embedded CRC Value Location Register
		{1, 0xA014,	0x00FF,	0xFFFF},//	Image Freeze Detection Threshold Register
		{1, 0xA022,	0x0000,	0xFFFF},//	Output Video Data CRC Enable Register
		{1, 0xA024,	0x0000,	0xFFFF},//	Output Video Data Freeze Detect Count Register
		{1, 0xA026,	0x0000,	0xFFFF},//	Input Data Region Expected CRC Register 0
		{1, 0xA028,	0x0000,	0xFFFF},//	Input Data Region Expected CRC Register 1
		{1, 0xB000,	0x0000,	0xFFFF},//	Warp Polynominal Line Buffer Check Register
		{1, 0xB002,	0x0000,	0xFFFF},//	Warp Polynominal CRC Register
		{1, 0xB004,	0x4635,	0xFFFF},//	Warp Polynominal Buffer 0 CRC 0 Register
		{1, 0xB006,	0x0000,	0xFFFF},//	Warp Polynominal Buffer 0 CRC 1 Register
		{1, 0xB008,	0x4CB5,	0xFFFF},//	Warp Polynominal Buffer 1 CRC 0 Register
		{1, 0xB00A,	0x0000,	0xFFFF},//	Warp Polynominal Buffer 1 CRC 1 Register
		{1, 0xC000,	0x0000,	0xFFFF},//	Histogram Enable Register
		{1, 0xC002,	0x0000,	0xFFFF},//	Histogram Check Region Width Register
		{1, 0xC004,	0x0000,	0xFFFF},//	Histogram Check Region X Register
		{1, 0xC006,	0x0000,	0xFFFF},//	Histogram Check Region Y Register
		{1, 0xC008,	0x0000,	0xFFFF},//	Histogram Check Region Height Register
		{1, 0xC00A,	0x0000,	0xFFFF},//	Histogram Threshold Inside IDR Register 0
		{1, 0xC00C,	0x0000,	0xFFFF},//	Histogram Threshold Inside IDR Register 1
		{1, 0xC00E,	0x0000,	0xFFFF},//	Histogram Threshold Outside IDR Register 0
		{1, 0xC010,	0x0000,	0xFFFF},//	Histogram Threshold Outside IDR Register 1
		{1, 0xD000,	0xD9A5,	0xFFFF},//	Occlusion Buffer Select Register
		{1, 0xD004,	0x0000,	0xFFFF},//	Occlusion Buffer CRC Register
		{1, 0xD006,	0x0000,	0xFFFF},//	Occlusion Buffer 0 CRC Register
		{1, 0xD008,	0x0000,	0xFFFF},//	Occlusion Buffer 1 CRC Register
		{1, 0xD00E,	0x1326,	0xFFFF},//	Occlusion Coefficient Register 0
		{1, 0xD010,	0x0007,	0xFFFF},//	Occlusion Coefficient Register 1
		{1, 0xD012,	0x0001,	0xFFFF},//	Occlusion Threshold Register
		{1, 0xD014,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 0
		{1, 0xD016,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 1
		{1, 0xD018,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 2
		{1, 0xD01A,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 3
		{1, 0xD01C,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 4
		{1, 0xD01E,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 5
		{1, 0xD020,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 6
		{1, 0xD022,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 7
		{1, 0xD024,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 8
		{1, 0xD026,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 9
		{1, 0xD028,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 10
		{1, 0xD02A,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 11
		{1, 0xD02C,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 12
		{1, 0xD02E,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 13
		{1, 0xD030,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 14
		{1, 0xD032,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 15
		{1, 0xD034,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 0 Register 0
		{1, 0xD036,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 0 Register 1
		{1, 0xD038,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 0 Register 2
		{1, 0xD03A,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 0 Register 3
		{1, 0xD03C,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 0 Register 4
		{1, 0xD03E,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 0 Register 5
		{1, 0xD040,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 0 Register 6
		{1, 0xD042,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 0 Register 7
		{1, 0xD044,	0x3232,	0xFFFF},//	Occlusion Color Threshold Buffer 0 Register 0
		{1, 0xD046,	0x0032,	0xFFFF},//	Occlusion Color Threshold Buffer 0 Register 1
		{1, 0xD048,	0x0000,	0xFFFF},//	Occlusion Black Pixel Detection Buffer 0 Register 0
		{1, 0xD04A,	0x0000,	0xFFFF},//	Occlusion Black Pixel Detection Buffer 0 Register 1
		{1, 0xD04C,	0x0000,	0xFFFF},//	Occlusion Black Pixel Detection Buffer 0 Register 2
		{1, 0xD04E,	0x0000,	0xFFFF},//	Occlusion Black Pixel Detection Buffer 0 Register 3
		{1, 0xD050,	0x0000,	0xFFFF},//	Occlusion Black Pixel Detection Buffer 0 Register 4
		{1, 0xD052,	0x0000,	0xFFFF},//	Occlusion Black Pixel Detection Buffer 0 Register 5
		{1, 0xD054,	0x0000,	0xFFFF},//	Occlusion Black Pixel Detection Buffer 0 Register 6
		{1, 0xD056,	0x0000,	0xFFFF},//	Occlusion Black Pixel Detection Buffer 0 Register 7
		{1, 0xD058,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 0 Register 0
		{1, 0xD05A,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 0 Register 1
		{1, 0xD05C,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 0 Register 2
		{1, 0xD05E,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 0 Register 3
		{1, 0xD060,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 0 Register 4
		{1, 0xD062,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 0 Register 5
		{1, 0xD064,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 0 Register 6
		{1, 0xD066,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 0 Register 7
		{1, 0xD068,	0x0200,	0xFFFF},//	Occlusion Average Luminance Threshold Buffer 0 Register
		{1, 0xD06A,	0x0200,	0xFFFF},//	Occlusion Black Pixel Ratio Threshold Buffer 0 Register
		{1, 0xD06C,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 0
		{1, 0xD06E,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 1
		{1, 0xD070,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 2
		{1, 0xD072,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 3
		{1, 0xD074,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 4
		{1, 0xD076,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 5
		{1, 0xD078,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 6
		{1, 0xD07A,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 7
		{1, 0xD07C,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 8
		{1, 0xD07E,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 9
		{1, 0xD080,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 10
		{1, 0xD082,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 11
		{1, 0xD084,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 12
		{1, 0xD086,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 13
		{1, 0xD088,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 14
		{1, 0xD08A,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 15
		{1, 0xD08C,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 1 Register 0
		{1, 0xD08E,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 1 Register 1
		{1, 0xD090,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 1 Register 2
		{1, 0xD092,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 1 Register 3
		{1, 0xD094,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 1 Register 4
		{1, 0xD096,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 1 Register 5
		{1, 0xD098,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 1 Register 6
		{1, 0xD09A,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 1 Register 7
		{1, 0xD09C,	0x0000,	0xFFFF},//	Occlusion Color Threshold Buffer 1 Register 0
		{1, 0xD09E,	0x0000,	0xFFFF},//	Occlusion Color Threshold Buffer 1 Register 1
		{1, 0xD0A0,	0x0000,	0xFFFF},//	Occlusion Black Pixel Check Enable Buffer 1 Register 0
		{1, 0xD0A2,	0x0000,	0xFFFF},//	Occlusion Black Pixel Check Enable Buffer 1 Register 1
		{1, 0xD0A4,	0x0000,	0xFFFF},//	Occlusion Black Pixel Check Enable Buffer 1 Register 2
		{1, 0xD0A6,	0x0000,	0xFFFF},//	Occlusion Black Pixel Check Enable Buffer 1 Register 3
		{1, 0xD0A8,	0x0000,	0xFFFF},//	Occlusion Black Pixel Check Enable Buffer 1 Register 4
		{1, 0xD0AA,	0x0000,	0xFFFF},//	Occlusion Black Pixel Check Enable Buffer 1 Register 5
		{1, 0xD0AC,	0x0000,	0xFFFF},//	Occlusion Black Pixel Check Enable Buffer 1 Register 6
		{1, 0xD0AE,	0x0000,	0xFFFF},//	Occlusion Black Pixel Check Enable Buffer 1 Register 7
		{1, 0xD0B0,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 1 Register 0
		{1, 0xD0B2,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 1 Register 1
		{1, 0xD0B4,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 1 Register 2
		{1, 0xD0B6,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 1 Register 3
		{1, 0xD0B8,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 1 Register 4
		{1, 0xD0BA,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 1 Register 5
		{1, 0xD0BC,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 1 Register 6
		{1, 0xD0BE,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 1 Register 7
		{1, 0xD0C0,	0x0000,	0xFFFF},//	Occlusion Average Luminance Threshold Buffer 1 Register
		{1, 0xD0C2,	0x0000,	0xFFFF},//	Occlusion Black Pixel Ratio Threshold Buffer 1 Register
		{1, 0x0010,	0x0001,	0xFFFF},//	System Initialization Trigger Register
		//{1, 0x0010,	0x0000,	0xFFFF},//	System Initialization Trigger Register

};
#endif

#if 1 // For Pattern Test 1280*640
TYEE_REG tyeeInitRegisterTable[]=
{
		//# REGISTER SEQUENCE - REGISTER(16)	VALUE(10)	MASK(16)	NAME
		{1, 0x0006,	0x0000,	0xFFFF},//	Scratch 0 Register
		{1, 0x0008,	0x0000,	0xFFFF},//	Scratch 1 Register
		{1, 0x000A,	0x0000,	0xFFFF},//	Scratch 2 Register
		{1, 0x000C,	0x0000,	0xFFFF},//	Scratch 3 Register
		{1, 0x0014,	0x0016,	0xFFFF},//	PLL Lock Time Register
		{1, 0x0016,	0x0276,	0xFFFF},//	DLL Lock Time Register
		{1, 0x0018,	0x0020,	0xFFFF},//	Rx Clock Detect Timeout Register
		{1, 0x001A,	0x0A4D,	0xFFFF},//	Input Vertical Sync Watchdog Register
		{1, 0x001C,	0x0A4D,	0xFFFF},//	Output Vertical Sync Watchdog Register
		{1, 0x001E,	0x1FFF,	0xFFFF},//	Output Horizontal Sync Watchdog Register
		{1, 0x1000,	0x0000,	0xFFFF},//	Clock Configuration Register
		{1, 0x1002,	0x0000,	0xFFFF},//	PLL Configuration Register 0
		{1, 0x1004,	0x1039,	0xFFFF},//	PLL Configuration Register 1
		{1, 0x1006,	0x1039,	0xFFFF},//	PLL Configuration Register 2
		{1, 0x100A,	0x0290,	0xFFFF},//	Spread Spectrum Clock Generator Configuration Register 0
		{1, 0x100C,	0x0290,	0xFFFF},//	Spread Spectrum Clock Generator Configuration Register 1
		{1, 0x2000,	0x0001,	0xFFFF},//	Self Test Pattern Register
		{1, 0x2002,	0x0500,	0xFFFF},//	Input Active Display Width Register
		{1, 0x2004,	0x0280,	0xFFFF},//	Input Active Display Height Register
		{1, 0x2006,	0x0004,	0xFFFF},//	Input Polarity Register
		{1, 0x2008,	0x0500,	0xFFFF},//	Input Data Region Width Register
		{1, 0x200A,	0x0280,	0xFFFF},//	Input Data Region Height Register
		{1, 0x200C,	0x0000,	0xFFFF},//	Input Data Region X Start Position Register
		{1, 0x200E,	0x0000,	0xFFFF},//	Input Data Region Y Start Position Register
		{1, 0x2010,	0x0044,	0xFFFF},//	OpenLDI Receiver Configuration Register
		{1, 0x2012,	0x0001,	0xFFFF},//	OpenLDI Receiver DLL Config Register
		{1, 0x3000,	0x0500,	0xFFFF},//	Output Active Width Register
		{1, 0x3002,	0x0280,	0xFFFF},//	Output Active Height Register
		{1, 0x3004,	0x055E,	0xFFFF},//	Output Horizontal Total Register
		{1, 0x3006,	0x0032,	0xFFFF},//	Output Horizontal Active Display Start Position Register
		{1, 0x3008,	0x000A,	0xFFFF},//	Output Horizontal Sync Width Register
		{1, 0x300A,	0x0000,	0xFFFF},//	Output Horizontal Sync Start Position Register
		{1, 0x300C,	0x028A,	0xFFFF},//	Output Vertical Total Register
		{1, 0x300E,	0x0006,	0xFFFF},//	Output Vertical Active Display Start Position Register
		{1, 0x3010,	0x0002,	0xFFFF},//	Output Vertical Sync Width Register
		{1, 0x3012,	0x0000,	0xFFFF},//	Output Vertical Sync Start Position Register
		{1, 0x3014,	0x0007,	0xFFFF},//	Output Polarity Register
		{1, 0x3016,	0x0000,	0xFFFF},//	Input/Output Sync Register
		{1, 0x3018,	0x0000,	0xFFFF},//	Input/Output Sync Horizontal Delay Register
		{1, 0x301A,	0x0004,	0xFFFF},//	Input/Output Sync Vertical Delay Register
		{1, 0x301C,	0x0000,	0xFFFF},//	Display Blank Register
		{1, 0x301E,	0xFFFF,	0xFFFF},//	Display Blank Color 0 Register
		{1, 0x3020,	0x0000,	0xFFFF},//	Display Blank Color 1 Register
		{1, 0x3022,	0x0010,	0xFFFF},//	OpenLDI Transmitter Configuration Register 0
		{1, 0x3024,	0x1440,	0xFFFF},//	OpenLDI Transmitter Configuration Register 1
		{1, 0x4000,	0x0000,	0xFFFF},//	Invalid Color 1 Register
		{1, 0x4002,	0x00FF,	0xFFFF},//	Invalid Color 2 Register
		{1, 0x4004,	0x0003,	0xFFFF},//	Interpolation Type Register
		{1, 0x4006,	0x0003,	0xFFFF},//	Output Line Delay Register
		{1, 0x4008,	0x0000,	0xFFFF},//	Non-AR Region 0 X Start Register
		{1, 0x400A,	0x0000,	0xFFFF},//	Non-AR Region 0 Y Start Register
		{1, 0x400C,	0x0000,	0xFFFF},//	Non-AR Region 0 Width Register
		{1, 0x400E,	0x0000,	0xFFFF},//	Non-AR Region 0 Height Register
		{1, 0x4010,	0x0000,	0xFFFF},//	Non-AR Region 1 X Start Register
		{1, 0x4012,	0x0000,	0xFFFF},//	Non-AR Region 1 Y Start Register
		{1, 0x4014,	0x0000,	0xFFFF},//	Non-AR Region 1 Width Register
		{1, 0x4016,	0x0000,	0xFFFF},//	Non-AR Region 1 Height Register
		{1, 0x5000,	0xD9A5,	0xFFFF},//	Polynominal Coefficient Buffer Select Register
		{1, 0x5004,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A0 Register 0
		{1, 0x5006,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A0 Register 1
		{1, 0x5008,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A1 Register 0
		{1, 0x500A,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A1 Register 1
		{1, 0x500C,	0x8000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A2 Register 0
		{1, 0x500E,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A2 Register 1
		{1, 0x5010,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A3 Register 0
		{1, 0x5012,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A3 Register 1
		{1, 0x5014,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A4 Register 0
		{1, 0x5016,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A4 Register 1
		{1, 0x5018,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A5 Register 0
		{1, 0x501A,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A5 Register 1
		{1, 0x501C,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A6 Register 0
		{1, 0x501E,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A6 Register 1
		{1, 0x5020,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A7 Register 0
		{1, 0x5022,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A7 Register 1
		{1, 0x5024,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A8 Register 0
		{1, 0x5026,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A8 Register 1
		{1, 0x5028,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A9 Register 0
		{1, 0x502A,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A9 Register 1
		{1, 0x502C,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A10 Register 0
		{1, 0x502E,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A10 Register 1
		{1, 0x5030,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A11 Register 0
		{1, 0x5032,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A11 Register 1
		{1, 0x5034,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A12 Register 0
		{1, 0x5036,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A12 Register 1
		{1, 0x5038,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A13 Register 0
		{1, 0x503A,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A13 Register 1
		{1, 0x503C,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A14 Register 0
		{1, 0x503E,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A14 Register 1
		{1, 0x5040,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B0 Register 0
		{1, 0x5042,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B0 Register 1
		{1, 0x5044,	0x8000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B1 Register 0
		{1, 0x5046,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B1 Register 1
		{1, 0x5048,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B2 Register 0
		{1, 0x504A,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B2 Register 1
		{1, 0x504C,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B3 Register 0
		{1, 0x504E,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B3 Register 1
		{1, 0x5050,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B4 Register 0
		{1, 0x5052,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B4 Register 1
		{1, 0x5054,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B5 Register 0
		{1, 0x5056,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B5 Register 1
		{1, 0x5058,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B6 Register 0
		{1, 0x505A,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B6 Register 1
		{1, 0x505C,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B7 Register 0
		{1, 0x505E,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B7 Register 1
		{1, 0x5060,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B8 Register 0
		{1, 0x5062,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B8 Register 1
		{1, 0x5064,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B9 Register 0
		{1, 0x5066,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B9 Register 1
		{1, 0x5068,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B10 Register 0
		{1, 0x506A,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B10 Register 1
		{1, 0x506C,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B11 Register 0
		{1, 0x506E,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B11 Register 1
		{1, 0x5070,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B12 Register 0
		{1, 0x5072,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B12 Register 1
		{1, 0x5074,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B13 Register 0
		{1, 0x5076,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B13 Register 1
		{1, 0x5078,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B14 Register 0
		{1, 0x507A,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B14 Register 1
		{1, 0x6000,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A0 Register 0
		{1, 0x6002,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A0 Register 1
		{1, 0x6004,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A1 Register 0
		{1, 0x6006,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A1 Register 1
		{1, 0x6008,	0x8000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A2 Register 0
		{1, 0x600A,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A2 Register 1
		{1, 0x600C,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A3 Register 0
		{1, 0x600E,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A3 Register 1
		{1, 0x6010,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A4 Register 0
		{1, 0x6012,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A4 Register 1
		{1, 0x6014,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A5 Register 0
		{1, 0x6016,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A5 Register 1
		{1, 0x6018,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A6 Register 0
		{1, 0x601A,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A6 Register 1
		{1, 0x601C,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A7 Register 0
		{1, 0x601E,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A7 Register 1
		{1, 0x6020,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A8 Register 0
		{1, 0x6022,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A8 Register 1
		{1, 0x6024,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A9 Register 0
		{1, 0x6026,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A9 Register 1
		{1, 0x6028,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A10 Register 0
		{1, 0x602A,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A10 Register 1
		{1, 0x602C,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A11 Register 0
		{1, 0x602E,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A11 Register 1
		{1, 0x6030,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A12 Register 0
		{1, 0x6032,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A12 Register 1
		{1, 0x6034,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A13 Register 0
		{1, 0x6036,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A13 Register 1
		{1, 0x6038,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A14 Register 0
		{1, 0x603A,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A14 Register 1
		{1, 0x603C,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B0 Register 0
		{1, 0x603E,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B0 Register 1
		{1, 0x6040,	0x8000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B1 Register 0
		{1, 0x6042,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B1 Register 1
		{1, 0x6044,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B2 Register 0
		{1, 0x6046,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B2 Register 1
		{1, 0x6048,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B3 Register 0
		{1, 0x604A,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B3 Register 1
		{1, 0x604C,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B4 Register 0
		{1, 0x604E,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B4 Register 1
		{1, 0x6050,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B5 Register 0
		{1, 0x6052,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B5 Register 1
		{1, 0x6054,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B6 Register 0
		{1, 0x6056,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B6 Register 1
		{1, 0x6058,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B7 Register 0
		{1, 0x605A,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B7 Register 1
		{1, 0x605C,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B8 Register 0
		{1, 0x605E,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B8 Register 1
		{1, 0x6060,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B9 Register 0
		{1, 0x6062,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B9 Register 1
		{1, 0x6064,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B10 Register 0
		{1, 0x6066,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B10 Register 1
		{1, 0x6068,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B11 Register 0
		{1, 0x606A,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B11 Register 1
		{1, 0x606C,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B12 Register 0
		{1, 0x606E,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B12 Register 1
		{1, 0x6070,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B13 Register 0
		{1, 0x6072,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B13 Register 1
		{1, 0x6074,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B14 Register 0
		{1, 0x6076,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B14 Register 1
		{1, 0x7000,	0xD9A5,	0xFFFF},//	Global Transform Coefficient Buffer Select Register
		{1, 0x7004,	0x8000,	0xFFFF},//	Global Transform Coefficient Buffer 0 A11 Register 0
		{1, 0x7006,	0x0000,	0xFFFF},//	Global Transform Coefficient Buffer 0 A11 Register 1
		{1, 0x7008,	0x0000,	0xFFFF},//	Global Transform Coefficient Buffer 0 A12 Register
		{1, 0x700A,	0x0000,	0xFFFF},//	Global Transform Coefficient Buffer 0 A13 Register
		{1, 0x700C,	0x0000,	0xFFFF},//	Global Transform Coefficient Buffer 0 A21 Register
		{1, 0x700E,	0x8000,	0xFFFF},//	Global Transform Coefficient Buffer 0 A22 Register 0
		{1, 0x7010,	0x0000,	0xFFFF},//	Global Transform Coefficient Buffer 0 A22 Register 1
		{1, 0x7012,	0x0000,	0xFFFF},//	Global Transform Coefficient Buffer 0 A23 Register
		{1, 0x7014,	0x8000,	0xFFFF},//	Global Transform Coefficient Buffer 1 A11 Register 0
		{1, 0x7016,	0x0000,	0xFFFF},//	Global Transform Coefficient Buffer 1 A11 Register 1
		{1, 0x7018,	0x0000,	0xFFFF},//	Global Transform Coefficient Buffer 1 A12 Register
		{1, 0x701A,	0x0000,	0xFFFF},//	Global Transform Coefficient Buffer 1 A13 Register
		{1, 0x701C,	0x0000,	0xFFFF},//	Global Transform Coefficient Buffer 1 A21 Register
		{1, 0x701E,	0x8000,	0xFFFF},//	Global Transform Coefficient Buffer 1 A22 Register 0
		{1, 0x7020,	0x0000,	0xFFFF},//	Global Transform Coefficient Buffer 1 A22 Register 1
		{1, 0x7022,	0x0000,	0xFFFF},//	Global Transform Coefficient Buffer 1 A23 Register
		{1, 0x7024,	0x0000,	0xFFFF},//	Global Transform Coefficient CRC Register
		{1, 0x7026,	0x7E8D,	0xFFFF},//	Global Transform Coefficient Buffer 0 CRC Register
		{1, 0x7028,	0x7E8D,	0xFFFF},//	Global Transform Coefficient Buffer 1 CRC Register
		{1, 0x702A,	0x0000,	0xFFFF},//	Global Transform Matrix Calculated CRC Register
		{1, 0x8000,	0xD9A5,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer Select Register
		{1, 0x8004,	0x8000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A11 Register 0
		{1, 0x8006,	0x0000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A11 Register 1
		{1, 0x8008,	0x0000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A12 Register
		{1, 0x800A,	0x0000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A13 Register
		{1, 0x800C,	0x0000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A21 Register
		{1, 0x800E,	0x8000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A22 Register 0
		{1, 0x8010,	0x0000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A22 Register 1
		{1, 0x8012,	0x0000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A23 Register
		{1, 0x8014,	0x8000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A11 Register 0
		{1, 0x8016,	0x0000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A11 Register 1
		{1, 0x8018,	0x0000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A12 Register
		{1, 0x801A,	0x0000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A13 Register
		{1, 0x801C,	0x0000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A21 Register
		{1, 0x801E,	0x8000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A22 Register 0
		{1, 0x8020,	0x0000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A22 Register 1
		{1, 0x8022,	0x0000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A23 Register
		{1, 0x8026,	0x0000,	0xFFFF},//	Warp Local Transform Update Register
		{1, 0x8028,	0x0000,	0xFFFF},//	Warp Local Transform Coefficient CRC Register
		{1, 0x802A,	0x7E8D,	0xFFFF},//	Warp Local Transform Coefficient Buffer 0 CRC Register
		{1, 0x802C,	0x7E8D,	0xFFFF},//	Warp Local Transform Coefficient Buffer 1 CRC Register
		{1, 0x802E,	0x0000,	0xFFFF},//	Warp Local Transform Coefficient Calculated CRC Register
		{1, 0x9000,	0x0000,	0xFFFF},//	GPIO Configuration Register
		{1, 0x9002,	0x0000,	0xFFFF},//	GPIO Output Control Register
		{1, 0x900E,	0x0000,	0xFFFF},//	Interrupt IRQ 0 Control Register 0
		{1, 0x9010,	0x0000,	0xFFFF},//	Interrupt IRQ 0 Control Register 1
		{1, 0x9014,	0x0000,	0xFFFF},//	Error Blank Control 0 Register
		{1, 0x9016,	0x0000,	0xFFFF},//	Error Blank Control 1 Register
		{1, 0x9018,	0x0000,	0xFFFF},//	Blinding Detection Enable Register
		{1, 0x901A,	0x1326,	0xFFFF},//	Blinding Detection Coefficient Register 0
		{1, 0x901C,	0x0007,	0xFFFF},//	Blinding Detection Coefficient Register 1
		{1, 0x901E,	0x0000,	0xFFFF},//	Blinding Threshold 1 Register 0
		{1, 0x9020,	0x0000,	0xFFFF},//	Blinding Threshold 1 Register 1
		{1, 0x9022,	0x0000,	0xFFFF},//	Blinding Threshold 2 Register 0
		{1, 0x9024,	0x0000,	0xFFFF},//	Blinding Threshold 2 Register 1
		{1, 0x9026,	0x0000,	0xFFFF},//	Blinding Threshold Register
		{1, 0x902C,	0x0001,	0xFFFF},//	TBLEN Configuration Register
		{1, 0x902E,	0x0000,	0xFFFF},//	TBLEN Trigger and Status Register
		{1, 0xA000,	0xD9A5,	0xFFFF},//	Register CRC Enable Register
		{1, 0xA002,	0x0000,	0xFFFF},//	Register CRC Method Register
		{1, 0xA004,	0xB2BE,	0xFFFF},//	Register CRC Expected Register
		{1, 0xA008,	0x0000,	0xFFFF},//	Input Video Data CRC Enable Register
		{1, 0xA00A,	0x0230,	0xFFFF},//	Input Video CRC Region Width Register
		{1, 0xA00C,	0x0118,	0xFFFF},//	Input Video CRC Region Height Register
		{1, 0xA00E,	0x0000,	0xFFFF},//	Input Video CRC Region X Start Position Register
		{1, 0xA010,	0x0000,	0xFFFF},//	Input Video CRC Region Y Start Position Register
		{1, 0xA012,	0x017C,	0xFFFF},//	Embedded CRC Value Location Register
		{1, 0xA014,	0x00FF,	0xFFFF},//	Image Freeze Detection Threshold Register
		{1, 0xA022,	0x0000,	0xFFFF},//	Output Video Data CRC Enable Register
		{1, 0xA024,	0x0000,	0xFFFF},//	Output Video Data Freeze Detect Count Register
		{1, 0xA026,	0x0000,	0xFFFF},//	Input Data Region Expected CRC Register 0
		{1, 0xA028,	0x0000,	0xFFFF},//	Input Data Region Expected CRC Register 1
		{1, 0xB000,	0x0000,	0xFFFF},//	Warp Polynominal Line Buffer Check Register
		{1, 0xB002,	0x0000,	0xFFFF},//	Warp Polynominal CRC Register
		{1, 0xB004,	0x4635,	0xFFFF},//	Warp Polynominal Buffer 0 CRC 0 Register
		{1, 0xB006,	0x0000,	0xFFFF},//	Warp Polynominal Buffer 0 CRC 1 Register
		{1, 0xB008,	0x4CB5,	0xFFFF},//	Warp Polynominal Buffer 1 CRC 0 Register
		{1, 0xB00A,	0x0000,	0xFFFF},//	Warp Polynominal Buffer 1 CRC 1 Register
		{1, 0xC000,	0x0000,	0xFFFF},//	Histogram Enable Register
		{1, 0xC002,	0x0000,	0xFFFF},//	Histogram Check Region Width Register
		{1, 0xC004,	0x0000,	0xFFFF},//	Histogram Check Region X Register
		{1, 0xC006,	0x0000,	0xFFFF},//	Histogram Check Region Y Register
		{1, 0xC008,	0x0000,	0xFFFF},//	Histogram Check Region Height Register
		{1, 0xC00A,	0x0000,	0xFFFF},//	Histogram Threshold Inside IDR Register 0
		{1, 0xC00C,	0x0000,	0xFFFF},//	Histogram Threshold Inside IDR Register 1
		{1, 0xC00E,	0x0000,	0xFFFF},//	Histogram Threshold Outside IDR Register 0
		{1, 0xC010,	0x0000,	0xFFFF},//	Histogram Threshold Outside IDR Register 1
		{1, 0xD000,	0xD9A5,	0xFFFF},//	Occlusion Buffer Select Register
		{1, 0xD004,	0x0000,	0xFFFF},//	Occlusion Buffer CRC Register
		{1, 0xD006,	0x0000,	0xFFFF},//	Occlusion Buffer 0 CRC Register
		{1, 0xD008,	0x0000,	0xFFFF},//	Occlusion Buffer 1 CRC Register
		{1, 0xD00E,	0x1326,	0xFFFF},//	Occlusion Coefficient Register 0
		{1, 0xD010,	0x0007,	0xFFFF},//	Occlusion Coefficient Register 1
		{1, 0xD012,	0x0001,	0xFFFF},//	Occlusion Threshold Register
		{1, 0xD014,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 0
		{1, 0xD016,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 1
		{1, 0xD018,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 2
		{1, 0xD01A,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 3
		{1, 0xD01C,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 4
		{1, 0xD01E,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 5
		{1, 0xD020,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 6
		{1, 0xD022,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 7
		{1, 0xD024,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 8
		{1, 0xD026,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 9
		{1, 0xD028,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 10
		{1, 0xD02A,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 11
		{1, 0xD02C,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 12
		{1, 0xD02E,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 13
		{1, 0xD030,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 14
		{1, 0xD032,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 15
		{1, 0xD034,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 0 Register 0
		{1, 0xD036,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 0 Register 1
		{1, 0xD038,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 0 Register 2
		{1, 0xD03A,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 0 Register 3
		{1, 0xD03C,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 0 Register 4
		{1, 0xD03E,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 0 Register 5
		{1, 0xD040,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 0 Register 6
		{1, 0xD042,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 0 Register 7
		{1, 0xD044,	0x3232,	0xFFFF},//	Occlusion Color Threshold Buffer 0 Register 0
		{1, 0xD046,	0x0032,	0xFFFF},//	Occlusion Color Threshold Buffer 0 Register 1
		{1, 0xD048,	0x0000,	0xFFFF},//	Occlusion Black Pixel Detection Buffer 0 Register 0
		{1, 0xD04A,	0x0000,	0xFFFF},//	Occlusion Black Pixel Detection Buffer 0 Register 1
		{1, 0xD04C,	0x0000,	0xFFFF},//	Occlusion Black Pixel Detection Buffer 0 Register 2
		{1, 0xD04E,	0x0000,	0xFFFF},//	Occlusion Black Pixel Detection Buffer 0 Register 3
		{1, 0xD050,	0x0000,	0xFFFF},//	Occlusion Black Pixel Detection Buffer 0 Register 4
		{1, 0xD052,	0x0000,	0xFFFF},//	Occlusion Black Pixel Detection Buffer 0 Register 5
		{1, 0xD054,	0x0000,	0xFFFF},//	Occlusion Black Pixel Detection Buffer 0 Register 6
		{1, 0xD056,	0x0000,	0xFFFF},//	Occlusion Black Pixel Detection Buffer 0 Register 7
		{1, 0xD058,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 0 Register 0
		{1, 0xD05A,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 0 Register 1
		{1, 0xD05C,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 0 Register 2
		{1, 0xD05E,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 0 Register 3
		{1, 0xD060,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 0 Register 4
		{1, 0xD062,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 0 Register 5
		{1, 0xD064,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 0 Register 6
		{1, 0xD066,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 0 Register 7
		{1, 0xD068,	0x0200,	0xFFFF},//	Occlusion Average Luminance Threshold Buffer 0 Register
		{1, 0xD06A,	0x0200,	0xFFFF},//	Occlusion Black Pixel Ratio Threshold Buffer 0 Register
		{1, 0xD06C,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 0
		{1, 0xD06E,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 1
		{1, 0xD070,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 2
		{1, 0xD072,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 3
		{1, 0xD074,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 4
		{1, 0xD076,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 5
		{1, 0xD078,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 6
		{1, 0xD07A,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 7
		{1, 0xD07C,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 8
		{1, 0xD07E,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 9
		{1, 0xD080,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 10
		{1, 0xD082,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 11
		{1, 0xD084,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 12
		{1, 0xD086,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 13
		{1, 0xD088,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 14
		{1, 0xD08A,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 15
		{1, 0xD08C,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 1 Register 0
		{1, 0xD08E,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 1 Register 1
		{1, 0xD090,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 1 Register 2
		{1, 0xD092,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 1 Register 3
		{1, 0xD094,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 1 Register 4
		{1, 0xD096,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 1 Register 5
		{1, 0xD098,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 1 Register 6
		{1, 0xD09A,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 1 Register 7
		{1, 0xD09C,	0x0000,	0xFFFF},//	Occlusion Color Threshold Buffer 1 Register 0
		{1, 0xD09E,	0x0000,	0xFFFF},//	Occlusion Color Threshold Buffer 1 Register 1
		{1, 0xD0A0,	0x0000,	0xFFFF},//	Occlusion Black Pixel Check Enable Buffer 1 Register 0
		{1, 0xD0A2,	0x0000,	0xFFFF},//	Occlusion Black Pixel Check Enable Buffer 1 Register 1
		{1, 0xD0A4,	0x0000,	0xFFFF},//	Occlusion Black Pixel Check Enable Buffer 1 Register 2
		{1, 0xD0A6,	0x0000,	0xFFFF},//	Occlusion Black Pixel Check Enable Buffer 1 Register 3
		{1, 0xD0A8,	0x0000,	0xFFFF},//	Occlusion Black Pixel Check Enable Buffer 1 Register 4
		{1, 0xD0AA,	0x0000,	0xFFFF},//	Occlusion Black Pixel Check Enable Buffer 1 Register 5
		{1, 0xD0AC,	0x0000,	0xFFFF},//	Occlusion Black Pixel Check Enable Buffer 1 Register 6
		{1, 0xD0AE,	0x0000,	0xFFFF},//	Occlusion Black Pixel Check Enable Buffer 1 Register 7
		{1, 0xD0B0,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 1 Register 0
		{1, 0xD0B2,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 1 Register 1
		{1, 0xD0B4,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 1 Register 2
		{1, 0xD0B6,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 1 Register 3
		{1, 0xD0B8,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 1 Register 4
		{1, 0xD0BA,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 1 Register 5
		{1, 0xD0BC,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 1 Register 6
		{1, 0xD0BE,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 1 Register 7
		{1, 0xD0C0,	0x0000,	0xFFFF},//	Occlusion Average Luminance Threshold Buffer 1 Register
		{1, 0xD0C2,	0x0000,	0xFFFF},//	Occlusion Black Pixel Ratio Threshold Buffer 1 Register
		{1, 0x0010,	0x0001,	0xFFFF},//	System Initialization Trigger Register
		//{1, 0x0010,	0x0000,	0xFFFF},//	System Initialization Trigger Register

};
#endif

#if 0 // For Demo TEST 1380*720
TYEE_REG tyeeInitRegisterTable[]=
{
		//# REGISTER SEQUENCE - REGISTER(16)	VALUE(10)	NAME
		{1, 0x0006, 0x0000, 0xFFFF}, //Scratch 0 Register
		{1, 0x0008, 0x0000, 0xFFFF}, //Scratch 1 Register
		{1, 0x000A, 0x0000, 0xFFFF}, //Scratch 2 Register
		{1, 0x000C, 0x0000, 0xFFFF}, //Scratch 3 Register
		{1, 0x0014, 0x0016, 0xFFFF}, //PLL Lock Time Register
		{1, 0x0016, 0x0276, 0xFFFF}, //DLL Lock Time Register
		{1, 0x0018, 0x0020, 0xFFFF}, //Rx Clock Detect Timeout Register
		{1, 0x001A, 0x0A4D, 0xFFFF}, //Input Vertical Sync Watchdog Register
		{1, 0x001C, 0x0A4D, 0xFFFF}, //Output Vertical Sync Watchdog Register
		{1, 0x001E, 0x1FFF, 0xFFFF}, //Output Horizontal Sync Watchdog Register
		{1, 0x1000, 0x0001, 0xFFFF}, //Clock Configuration Register
		{1, 0x1002, 0x0000, 0xFFFF}, //PLL Configuration Register 0
		{1, 0x1004, 0x0A0B, 0xFFFF}, //PLL Configuration Register 1
		{1, 0x1006, 0x0B21, 0xFFFF}, //PLL Configuration Register 2
		{1, 0x100A, 0x0290, 0xFFFF}, //Spread Spectrum Clock Generator Configuration Register 0
		{1, 0x100C, 0x0290, 0xFFFF}, //Spread Spectrum Clock Generator Configuration Register 1
		{1, 0x2000, 0x0000, 0xFFFF}, //Self Test Pattern Register
		{1, 0x2002, 0x0500, 0xFFFF}, //Input Active Display Width Register
		{1, 0x2004, 0x02D0, 0xFFFF}, //Input Active Display Height Register
		{1, 0x2006, 0x0004, 0xFFFF}, //Input Polarity Register
		{1, 0x2008, 0x0500, 0xFFFF}, //Input Data Region Width Register
		{1, 0x200A, 0x02D0, 0xFFFF}, //Input Data Region Height Register
		{1, 0x200C, 0x0000, 0xFFFF}, //Input Data Region X Start Position Register
		{1, 0x200E, 0x0000, 0xFFFF}, //Input Data Region Y Start Position Register
		{1, 0x2010, 0x004C, 0xFFFF}, //OpenLDI Receiver Configuration Register
		{1, 0x2012, 0x0001, 0xFFFF}, //OpenLDI Receiver DLL Config Register
		{1, 0x3000, 0x0500, 0xFFFF}, //Output Active Width Register
		{1, 0x3002, 0x02D0, 0xFFFF}, //Output Active Height Register
		{1, 0x3004, 0x0672, 0xFFFF}, //Output Horizontal Total Register
		{1, 0x3006, 0x0104, 0xFFFF}, //Output Horizontal Active Display Start Position Register
		{1, 0x3008, 0x0028, 0xFFFF}, //Output Horizontal Sync Width Register
		{1, 0x300A, 0x0000, 0xFFFF}, //Output Horizontal Sync Start Position Register
		{1, 0x300C, 0x02EE, 0xFFFF}, //Output Vertical Total Register
		{1, 0x300E, 0x0019, 0xFFFF}, //Output Vertical Active Display Start Position Register
		{1, 0x3010, 0x0005, 0xFFFF}, //Output Vertical Sync Width Register
		{1, 0x3012, 0x0000, 0xFFFF}, //Output Vertical Sync Start Position Register
		{1, 0x3014, 0x0007, 0xFFFF}, //Output Polarity Register
		{1, 0x3016, 0x0000, 0xFFFF}, //Input/Output Sync Register
		{1, 0x3018, 0x0500, 0xFFFF}, //Input/Output Sync Horizontal Delay Register
		{1, 0x301A, 0x0050, 0xFFFF}, //Input/Output Sync Vertical Delay Register
		{1, 0x301C, 0x0000, 0xFFFF}, //Display Blank Register
		{1, 0x301E, 0xFF00, 0xFFFF}, //Display Blank Color 0 Register
		{1, 0x3020, 0x00FF, 0xFFFF}, //Display Blank Color 1 Register
		{1, 0x3022, 0x0010, 0xFFFF}, //OpenLDI Transmitter Configuration Register 0
		{1, 0x3024, 0x1280, 0xFFFF}, //OpenLDI Transmitter Configuration Register 1
		{1, 0x4000, 0x00FF, 0xFFFF}, //Invalid Color 1 Register
		{1, 0x4002, 0x0000, 0xFFFF}, //Invalid Color 2 Register
		{1, 0x4004, 0x0003, 0xFFFF}, //Interpolation Type Register
		{1, 0x4006, 0x0050, 0xFFFF}, //Output Line Delay Register
		{1, 0x4008, 0x0000, 0xFFFF}, //Non-AR Region 0 X Start Register
		{1, 0x400A, 0x0000, 0xFFFF}, //Non-AR Region 0 Y Start Register
		{1, 0x400C, 0x0000, 0xFFFF}, //Non-AR Region 0 Width Register
		{1, 0x400E, 0x0000, 0xFFFF}, //Non-AR Region 0 Height Register
		{1, 0x4010, 0x0000, 0xFFFF}, //Non-AR Region 1 X Start Register
		{1, 0x4012, 0x0000, 0xFFFF}, //Non-AR Region 1 Y Start Register
		{1, 0x4014, 0x0000, 0xFFFF}, //Non-AR Region 1 Width Register
		{1, 0x4016, 0x0000, 0xFFFF}, //Non-AR Region 1 Height Register
		{1, 0x5000, 0xD9A5, 0xFFFF}, //Polynominal Coefficient Buffer Select Register
		{1, 0x5004, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 A0 Register 0
		{1, 0x5006, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 A0 Register 1
		{1, 0x5008, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 A1 Register 0
		{1, 0x500A, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 A1 Register 1
		{1, 0x500C, 0x8000, 0xFFFF}, //Polynominal Coefficient Buffer 0 A2 Register 0
		{1, 0x500E, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 A2 Register 1
		{1, 0x5010, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 A3 Register 0
		{1, 0x5012, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 A3 Register 1
		{1, 0x5014, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 A4 Register 0
		{1, 0x5016, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 A4 Register 1
		{1, 0x5018, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 A5 Register 0
		{1, 0x501A, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 A5 Register 1
		{1, 0x501C, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 A6 Register 0
		{1, 0x501E, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 A6 Register 1
		{1, 0x5020, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 A7 Register 0
		{1, 0x5022, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 A7 Register 1
		{1, 0x5024, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 A8 Register 0
		{1, 0x5026, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 A8 Register 1
		{1, 0x5028, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 A9 Register 0
		{1, 0x502A, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 A9 Register 1
		{1, 0x502C, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 A10 Register 0
		{1, 0x502E, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 A10 Register 1
		{1, 0x5030, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 A11 Register 0
		{1, 0x5032, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 A11 Register 1
		{1, 0x5034, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 A12 Register 0
		{1, 0x5036, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 A12 Register 1
		{1, 0x5038, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 A13 Register 0
		{1, 0x503A, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 A13 Register 1
		{1, 0x503C, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 A14 Register 0
		{1, 0x503E, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 A14 Register 1
		{1, 0x5040, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 B0 Register 0
		{1, 0x5042, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 B0 Register 1
		{1, 0x5044, 0x8000, 0xFFFF}, //Polynominal Coefficient Buffer 0 B1 Register 0
		{1, 0x5046, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 B1 Register 1
		{1, 0x5048, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 B2 Register 0
		{1, 0x504A, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 B2 Register 1
		{1, 0x504C, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 B3 Register 0
		{1, 0x504E, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 B3 Register 1
		{1, 0x5050, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 B4 Register 0
		{1, 0x5052, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 B4 Register 1
		{1, 0x5054, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 B5 Register 0
		{1, 0x5056, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 B5 Register 1
		{1, 0x5058, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 B6 Register 0
		{1, 0x505A, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 B6 Register 1
		{1, 0x505C, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 B7 Register 0
		{1, 0x505E, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 B7 Register 1
		{1, 0x5060, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 B8 Register 0
		{1, 0x5062, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 B8 Register 1
		{1, 0x5064, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 B9 Register 0
		{1, 0x5066, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 B9 Register 1
		{1, 0x5068, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 B10 Register 0
		{1, 0x506A, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 B10 Register 1
		{1, 0x506C, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 B11 Register 0
		{1, 0x506E, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 B11 Register 1
		{1, 0x5070, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 B12 Register 0
		{1, 0x5072, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 B12 Register 1
		{1, 0x5074, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 B13 Register 0
		{1, 0x5076, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 B13 Register 1
		{1, 0x5078, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 B14 Register 0
		{1, 0x507A, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 0 B14 Register 1
		{1, 0x6000, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 A0 Register 0
		{1, 0x6002, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 A0 Register 1
		{1, 0x6004, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 A1 Register 0
		{1, 0x6006, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 A1 Register 1
		{1, 0x6008, 0x8000, 0xFFFF}, //Polynominal Coefficient Buffer 1 A2 Register 0
		{1, 0x600A, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 A2 Register 1
		{1, 0x600C, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 A3 Register 0
		{1, 0x600E, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 A3 Register 1
		{1, 0x6010, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 A4 Register 0
		{1, 0x6012, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 A4 Register 1
		{1, 0x6014, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 A5 Register 0
		{1, 0x6016, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 A5 Register 1
		{1, 0x6018, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 A6 Register 0
		{1, 0x601A, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 A6 Register 1
		{1, 0x601C, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 A7 Register 0
		{1, 0x601E, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 A7 Register 1
		{1, 0x6020, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 A8 Register 0
		{1, 0x6022, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 A8 Register 1
		{1, 0x6024, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 A9 Register 0
		{1, 0x6026, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 A9 Register 1
		{1, 0x6028, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 A10 Register 0
		{1, 0x602A, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 A10 Register 1
		{1, 0x602C, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 A11 Register 0
		{1, 0x602E, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 A11 Register 1
		{1, 0x6030, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 A12 Register 0
		{1, 0x6032, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 A12 Register 1
		{1, 0x6034, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 A13 Register 0
		{1, 0x6036, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 A13 Register 1
		{1, 0x6038, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 A14 Register 0
		{1, 0x603A, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 A14 Register 1
		{1, 0x603C, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 B0 Register 0
		{1, 0x603E, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 B0 Register 1
		{1, 0x6040, 0x8000, 0xFFFF}, //Polynominal Coefficient Buffer 1 B1 Register 0
		{1, 0x6042, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 B1 Register 1
		{1, 0x6044, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 B2 Register 0
		{1, 0x6046, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 B2 Register 1
		{1, 0x6048, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 B3 Register 0
		{1, 0x604A, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 B3 Register 1
		{1, 0x604C, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 B4 Register 0
		{1, 0x604E, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 B4 Register 1
		{1, 0x6050, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 B5 Register 0
		{1, 0x6052, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 B5 Register 1
		{1, 0x6054, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 B6 Register 0
		{1, 0x6056, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 B6 Register 1
		{1, 0x6058, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 B7 Register 0
		{1, 0x605A, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 B7 Register 1
		{1, 0x605C, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 B8 Register 0
		{1, 0x605E, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 B8 Register 1
		{1, 0x6060, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 B9 Register 0
		{1, 0x6062, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 B9 Register 1
		{1, 0x6064, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 B10 Register 0
		{1, 0x6066, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 B10 Register 1
		{1, 0x6068, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 B11 Register 0
		{1, 0x606A, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 B11 Register 1
		{1, 0x606C, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 B12 Register 0
		{1, 0x606E, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 B12 Register 1
		{1, 0x6070, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 B13 Register 0
		{1, 0x6072, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 B13 Register 1
		{1, 0x6074, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 B14 Register 0
		{1, 0x6076, 0x0000, 0xFFFF}, //Polynominal Coefficient Buffer 1 B14 Register 1
		{1, 0x7000, 0xD9A5, 0xFFFF}, //Global Transform Coefficient Buffer Select Register
		{1, 0x7004, 0x8000, 0xFFFF}, //Global Transform Coefficient Buffer 0 A11 Register 0
		{1, 0x7006, 0x0000, 0xFFFF}, //Global Transform Coefficient Buffer 0 A11 Register 1
		{1, 0x7008, 0x0000, 0xFFFF}, //Global Transform Coefficient Buffer 0 A12 Register
		{1, 0x700A, 0x0000, 0xFFFF}, //Global Transform Coefficient Buffer 0 A13 Register
		{1, 0x700C, 0x0000, 0xFFFF}, //Global Transform Coefficient Buffer 0 A21 Register
		{1, 0x700E, 0x8000, 0xFFFF}, //Global Transform Coefficient Buffer 0 A22 Register 0
		{1, 0x7010, 0x0000, 0xFFFF}, //Global Transform Coefficient Buffer 0 A22 Register 1
		{1, 0x7012, 0x0000, 0xFFFF}, //Global Transform Coefficient Buffer 0 A23 Register
		{1, 0x7014, 0x8000, 0xFFFF}, //Global Transform Coefficient Buffer 1 A11 Register 0
		{1, 0x7016, 0x0000, 0xFFFF}, //Global Transform Coefficient Buffer 1 A11 Register 1
		{1, 0x7018, 0x0000, 0xFFFF}, //Global Transform Coefficient Buffer 1 A12 Register
		{1, 0x701A, 0x0000, 0xFFFF}, //Global Transform Coefficient Buffer 1 A13 Register
		{1, 0x701C, 0x0000, 0xFFFF}, //Global Transform Coefficient Buffer 1 A21 Register
		{1, 0x701E, 0x8000, 0xFFFF}, //Global Transform Coefficient Buffer 1 A22 Register 0
		{1, 0x7020, 0x0000, 0xFFFF}, //Global Transform Coefficient Buffer 1 A22 Register 1
		{1, 0x7022, 0x0000, 0xFFFF}, //Global Transform Coefficient Buffer 1 A23 Register
		{1, 0x7024, 0x0000, 0xFFFF}, //Global Transform Coefficient CRC Register
		{1, 0x7026, 0x7E8D, 0xFFFF}, //Global Transform Coefficient Buffer 0 CRC Register
		{1, 0x7028, 0x7E8D, 0xFFFF}, //Global Transform Coefficient Buffer 1 CRC Register
		{1, 0x702A, 0x0000, 0xFFFF}, //Global Transform Matrix Calculated CRC Register
		{1, 0x8000, 0xD9A5, 0xFFFF}, //Warp Local Transform Matrix Coefficient Buffer Select Register
		{1, 0x8004, 0x8000, 0xFFFF}, //Warp Local Transform Matrix Coefficient Buffer 0 A11 Register 0
		{1, 0x8006, 0x0000, 0xFFFF}, //Warp Local Transform Matrix Coefficient Buffer 0 A11 Register 1
		{1, 0x8008, 0x0000, 0xFFFF}, //Warp Local Transform Matrix Coefficient Buffer 0 A12 Register
		{1, 0x800A, 0x0000, 0xFFFF}, //Warp Local Transform Matrix Coefficient Buffer 0 A13 Register
		{1, 0x800C, 0x0000, 0xFFFF}, //Warp Local Transform Matrix Coefficient Buffer 0 A21 Register
		{1, 0x800E, 0x8000, 0xFFFF}, //Warp Local Transform Matrix Coefficient Buffer 0 A22 Register 0
		{1, 0x8010, 0x0000, 0xFFFF}, //Warp Local Transform Matrix Coefficient Buffer 0 A22 Register 1
		{1, 0x8012, 0x0000, 0xFFFF}, //Warp Local Transform Matrix Coefficient Buffer 0 A23 Register
		{1, 0x8014, 0x8000, 0xFFFF}, //Warp Local Transform Matrix Coefficient Buffer 0 A11 Register 0
		{1, 0x8016, 0x0000, 0xFFFF}, //Warp Local Transform Matrix Coefficient Buffer 0 A11 Register 1
		{1, 0x8018, 0x0000, 0xFFFF}, //Warp Local Transform Matrix Coefficient Buffer 0 A12 Register
		{1, 0x801A, 0x0000, 0xFFFF}, //Warp Local Transform Matrix Coefficient Buffer 0 A13 Register
		{1, 0x801C, 0x0000, 0xFFFF}, //Warp Local Transform Matrix Coefficient Buffer 0 A21 Register
		{1, 0x801E, 0x8000, 0xFFFF}, //Warp Local Transform Matrix Coefficient Buffer 0 A22 Register 0
		{1, 0x8020, 0x0000, 0xFFFF}, //Warp Local Transform Matrix Coefficient Buffer 0 A22 Register 1
		{1, 0x8022, 0x0000, 0xFFFF}, //Warp Local Transform Matrix Coefficient Buffer 0 A23 Register
		{1, 0x8026, 0x0000, 0xFFFF}, //Warp Local Transform Update Register
		{1, 0x8028, 0x0000, 0xFFFF}, //Warp Local Transform Coefficient CRC Register
		{1, 0x802A, 0x7E8D, 0xFFFF}, //Warp Local Transform Coefficient Buffer 0 CRC Register
		{1, 0x802C, 0x7E8D, 0xFFFF}, //Warp Local Transform Coefficient Buffer 1 CRC Register
		{1, 0x802E, 0x0000, 0xFFFF}, //Warp Local Transform Coefficient Calculated CRC Register
		{1, 0x9000, 0x0000, 0xFFFF}, //GPIO Configuration Register
		{1, 0x9002, 0x0000, 0xFFFF}, //GPIO Output Control Register
		{1, 0x9006, 0xFFFF, 0xFFFF}, //GPIO Output Control Register
		{1, 0x9008, 0xFFFF, 0xFFFF}, //GPIO Output Control Register
		{1, 0x900E, 0x0000, 0xFFFF}, //Interrupt IRQ 0 Control Register 0
		{1, 0x9010, 0x0000, 0xFFFF}, //Interrupt IRQ 0 Control Register 1
		{1, 0x9014, 0x0000, 0xFFFF}, //Error Blank Control 0 Register
		{1, 0x9016, 0x0000, 0xFFFF}, //Error Blank Control 1 Register
		{1, 0x9018, 0x0000, 0xFFFF}, //Blinding Detection Enable Register
		{1, 0x901A, 0x1326, 0xFFFF}, //Blinding Detection Coefficient Register 0
		{1, 0x901C, 0x0007, 0xFFFF}, //Blinding Detection Coefficient Register 1
		{1, 0x901E, 0x0000, 0xFFFF}, //Blinding Threshold 1 Register 0
		{1, 0x9020, 0x0000, 0xFFFF}, //Blinding Threshold 1 Register 1
		{1, 0x9022, 0x0000, 0xFFFF}, //Blinding Threshold 2 Register 0
		{1, 0x9024, 0x0000, 0xFFFF}, //Blinding Threshold 2 Register 1
		{1, 0x9026, 0x0000, 0xFFFF}, //Blinding Threshold Register
		{1, 0x902C, 0x0001, 0xFFFF}, //TBLEN Configuration Register
		{1, 0x902E, 0x0000, 0xFFFF}, //TBLEN Trigger and Status Register
		{1, 0xA000, 0xD9A5, 0xFFFF}, //Register CRC Enable Register
		{1, 0xA002, 0x0000, 0xFFFF}, //Register CRC Method Register
		{1, 0xA004, 0xC9D3, 0xFFFF}, //Register CRC Expected Register
		{1, 0xA008, 0x0000, 0xFFFF}, //Input Video Data CRC Enable Register
		{1, 0xA00A, 0x0230, 0xFFFF}, //Input Video CRC Region Width Register
		{1, 0xA00C, 0x0118, 0xFFFF}, //Input Video CRC Region Height Register
		{1, 0xA00E, 0x0000, 0xFFFF}, //Input Video CRC Region X Start Position Register
		{1, 0xA010, 0x0000, 0xFFFF}, //Input Video CRC Region Y Start Position Register
		{1, 0xA012, 0x017C, 0xFFFF}, //Embedded CRC Value Location Register
		{1, 0xA014, 0x00FF, 0xFFFF}, //Image Freeze Detection Threshold Register
		{1, 0xA022, 0x0000, 0xFFFF}, //Output Video Data CRC Enable Register
		{1, 0xA024, 0x0000, 0xFFFF}, //Output Video Data Freeze Detect Count Register
		{1, 0xA026, 0x0000, 0xFFFF}, //Input Data Region Expected CRC Register 0
		{1, 0xA028, 0x0000, 0xFFFF}, //Input Data Region Expected CRC Register 1
		{1, 0xB000, 0x0000, 0xFFFF}, //Warp Polynominal Line Buffer Check Register
		{1, 0xB002, 0x0000, 0xFFFF}, //Warp Polynominal CRC Register
		{1, 0xB004, 0x4406, 0xFFFF}, //Warp Polynominal Buffer 0 CRC 0 Register
		{1, 0xB006, 0x0000, 0xFFFF}, //Warp Polynominal Buffer 0 CRC 1 Register
		{1, 0xB008, 0x4CB5, 0xFFFF}, //Warp Polynominal Buffer 1 CRC 0 Register
		{1, 0xB00A, 0x0000, 0xFFFF}, //Warp Polynominal Buffer 1 CRC 1 Register
		{1, 0xC000, 0x0000, 0xFFFF}, //Histogram Enable Register
		{1, 0xC002, 0x0000, 0xFFFF}, //Histogram Check Region Width Register
		{1, 0xC004, 0x0000, 0xFFFF}, //Histogram Check Region X Register
		{1, 0xC006, 0x0000, 0xFFFF}, //Histogram Check Region Y Register
		{1, 0xC008, 0x0000, 0xFFFF}, //Histogram Check Region Height Register
		{1, 0xC00A, 0x0000, 0xFFFF}, //Histogram Threshold Inside IDR Register 0
		{1, 0xC00C, 0x0000, 0xFFFF}, //Histogram Threshold Inside IDR Register 1
		{1, 0xD000, 0xD9A5, 0xFFFF}, //Occlusion Buffer Select Register
		{1, 0xD004, 0x0000, 0xFFFF}, //Occlusion Buffer CRC Register
		{1, 0xD006, 0x0000, 0xFFFF}, //Occlusion Buffer 0 CRC Register
		{1, 0xD008, 0x0000, 0xFFFF}, //Occlusion Buffer 1 CRC Register
		{1, 0xD00E, 0x1326, 0xFFFF}, //Occlusion Coefficient Register 0
		{1, 0xD010, 0x0007, 0xFFFF}, //Occlusion Coefficient Register 1
		{1, 0xD012, 0x0001, 0xFFFF}, //Occlusion Threshold Register
		{1, 0xD014, 0x0000, 0xFFFF}, //Occlusion Column Width Buffer 0 Register 0
		{1, 0xD016, 0x0000, 0xFFFF}, //Occlusion Column Width Buffer 0 Register 1
		{1, 0xD018, 0x0000, 0xFFFF}, //Occlusion Column Width Buffer 0 Register 2
		{1, 0xD01A, 0x0000, 0xFFFF}, //Occlusion Column Width Buffer 0 Register 3
		{1, 0xD01C, 0x0000, 0xFFFF}, //Occlusion Column Width Buffer 0 Register 4
		{1, 0xD01E, 0x0000, 0xFFFF}, //Occlusion Column Width Buffer 0 Register 5
		{1, 0xD020, 0x0000, 0xFFFF}, //Occlusion Column Width Buffer 0 Register 6
		{1, 0xD022, 0x0000, 0xFFFF}, //Occlusion Column Width Buffer 0 Register 7
		{1, 0xD024, 0x0000, 0xFFFF}, //Occlusion Column Width Buffer 0 Register 8
		{1, 0xD026, 0x0000, 0xFFFF}, //Occlusion Column Width Buffer 0 Register 9
		{1, 0xD028, 0x0000, 0xFFFF}, //Occlusion Column Width Buffer 0 Register 10
		{1, 0xD02A, 0x0000, 0xFFFF}, //Occlusion Column Width Buffer 0 Register 11
		{1, 0xD02C, 0x0000, 0xFFFF}, //Occlusion Column Width Buffer 0 Register 12
		{1, 0xD02E, 0x0000, 0xFFFF}, //Occlusion Column Width Buffer 0 Register 13
		{1, 0xD030, 0x0000, 0xFFFF}, //Occlusion Column Width Buffer 0 Register 14
		{1, 0xD032, 0x0000, 0xFFFF}, //Occlusion Column Width Buffer 0 Register 15
		{1, 0xD034, 0x0000, 0xFFFF}, //Occlusion Row Height Buffer 0 Register 0
		{1, 0xD036, 0x0000, 0xFFFF}, //Occlusion Row Height Buffer 0 Register 1
		{1, 0xD038, 0x0000, 0xFFFF}, //Occlusion Row Height Buffer 0 Register 2
		{1, 0xD03A, 0x0000, 0xFFFF}, //Occlusion Row Height Buffer 0 Register 3
		{1, 0xD03C, 0x0000, 0xFFFF}, //Occlusion Row Height Buffer 0 Register 4
		{1, 0xD03E, 0x0000, 0xFFFF}, //Occlusion Row Height Buffer 0 Register 5
		{1, 0xD040, 0x0000, 0xFFFF}, //Occlusion Row Height Buffer 0 Register 6
		{1, 0xD042, 0x0000, 0xFFFF}, //Occlusion Row Height Buffer 0 Register 7
		{1, 0xD044, 0x3232, 0xFFFF}, //Occlusion Color Threshold Buffer 0 Register 0
		{1, 0xD046, 0x0032, 0xFFFF}, //Occlusion Color Threshold Buffer 0 Register 1
		{1, 0xD048, 0x0000, 0xFFFF}, //Occlusion Black Pixel Detection Buffer 0 Register 0
		{1, 0xD04A, 0x0000, 0xFFFF}, //Occlusion Black Pixel Detection Buffer 0 Register 1
		{1, 0xD04C, 0x0000, 0xFFFF}, //Occlusion Black Pixel Detection Buffer 0 Register 2
		{1, 0xD04E, 0x0000, 0xFFFF}, //Occlusion Black Pixel Detection Buffer 0 Register 3
		{1, 0xD050, 0x0000, 0xFFFF}, //Occlusion Black Pixel Detection Buffer 0 Register 4
		{1, 0xD052, 0x0000, 0xFFFF}, //Occlusion Black Pixel Detection Buffer 0 Register 5
		{1, 0xD054, 0x0000, 0xFFFF}, //Occlusion Black Pixel Detection Buffer 0 Register 6
		{1, 0xD056, 0x0000, 0xFFFF}, //Occlusion Black Pixel Detection Buffer 0 Register 7
		{1, 0xD058, 0x0000, 0xFFFF}, //Occlusion Luminance Check Enable Buffer 0 Register 0
		{1, 0xD05A, 0x0000, 0xFFFF}, //Occlusion Luminance Check Enable Buffer 0 Register 1
		{1, 0xD05C, 0x0000, 0xFFFF}, //Occlusion Luminance Check Enable Buffer 0 Register 2
		{1, 0xD05E, 0x0000, 0xFFFF}, //Occlusion Luminance Check Enable Buffer 0 Register 3
		{1, 0xD060, 0x0000, 0xFFFF}, //Occlusion Luminance Check Enable Buffer 0 Register 4
		{1, 0xD062, 0x0000, 0xFFFF}, //Occlusion Luminance Check Enable Buffer 0 Register 5
		{1, 0xD064, 0x0000, 0xFFFF}, //Occlusion Luminance Check Enable Buffer 0 Register 6
		{1, 0xD066, 0x0000, 0xFFFF}, //Occlusion Luminance Check Enable Buffer 0 Register 7
		{1, 0xD068, 0x0200, 0xFFFF}, //Occlusion Average Luminance Threshold Buffer 0 Register
		{1, 0xD06A, 0x0200, 0xFFFF}, //Occlusion Black Pixel Ratio Threshold Buffer 0 Register
		{1, 0xD06C, 0x0000, 0xFFFF}, //Occlusion Column Width Buffer 1 Register 0
		{1, 0xD06E, 0x0000, 0xFFFF}, //Occlusion Column Width Buffer 1 Register 1
		{1, 0xD070, 0x0000, 0xFFFF}, //Occlusion Column Width Buffer 1 Register 2
		{1, 0xD072, 0x0000, 0xFFFF}, //Occlusion Column Width Buffer 1 Register 3
		{1, 0xD074, 0x0000, 0xFFFF}, //Occlusion Column Width Buffer 1 Register 4
		{1, 0xD076, 0x0000, 0xFFFF}, //Occlusion Column Width Buffer 1 Register 5
		{1, 0xD078, 0x0000, 0xFFFF}, //Occlusion Column Width Buffer 1 Register 6
		{1, 0xD07A, 0x0000, 0xFFFF}, //Occlusion Column Width Buffer 1 Register 7
		{1, 0xD07C, 0x0000, 0xFFFF}, //Occlusion Column Width Buffer 1 Register 8
		{1, 0xD07E, 0x0000, 0xFFFF}, //Occlusion Column Width Buffer 1 Register 9
		{1, 0xD080, 0x0000, 0xFFFF}, //Occlusion Column Width Buffer 1 Register 10
		{1, 0xD082, 0x0000, 0xFFFF}, //Occlusion Column Width Buffer 1 Register 11
		{1, 0xD084, 0x0000, 0xFFFF}, //Occlusion Column Width Buffer 1 Register 12
		{1, 0xD086, 0x0000, 0xFFFF}, //Occlusion Column Width Buffer 1 Register 13
		{1, 0xD088, 0x0000, 0xFFFF}, //Occlusion Column Width Buffer 1 Register 14
		{1, 0xD08A, 0x0000, 0xFFFF}, //Occlusion Column Width Buffer 1 Register 15
		{1, 0xD08C, 0x0000, 0xFFFF}, //Occlusion Row Height Buffer 1 Register 0
		{1, 0xD08E, 0x0000, 0xFFFF}, //Occlusion Row Height Buffer 1 Register 1
		{1, 0xD090, 0x0000, 0xFFFF}, //Occlusion Row Height Buffer 1 Register 2
		{1, 0xD092, 0x0000, 0xFFFF}, //Occlusion Row Height Buffer 1 Register 3
		{1, 0xD094, 0x0000, 0xFFFF}, //Occlusion Row Height Buffer 1 Register 4
		{1, 0xD096, 0x0000, 0xFFFF}, //Occlusion Row Height Buffer 1 Register 5
		{1, 0xD098, 0x0000, 0xFFFF}, //Occlusion Row Height Buffer 1 Register 6
		{1, 0xD09A, 0x0000, 0xFFFF}, //Occlusion Row Height Buffer 1 Register 7
		{1, 0xD09C, 0x0000, 0xFFFF}, //Occlusion Color Threshold Buffer 1 Register 0
		{1, 0xD09E, 0x0000, 0xFFFF}, //Occlusion Color Threshold Buffer 1 Register 1
		{1, 0xD0A0, 0x0000, 0xFFFF}, //Occlusion Black Pixel Check Enable Buffer 1 Register 0
		{1, 0xD0A2, 0x0000, 0xFFFF}, //Occlusion Black Pixel Check Enable Buffer 1 Register 1
		{1, 0xD0A4, 0x0000, 0xFFFF}, //Occlusion Black Pixel Check Enable Buffer 1 Register 2
		{1, 0xD0A6, 0x0000, 0xFFFF}, //Occlusion Black Pixel Check Enable Buffer 1 Register 3
		{1, 0xD0A8, 0x0000, 0xFFFF}, //Occlusion Black Pixel Check Enable Buffer 1 Register 4
		{1, 0xD0AA, 0x0000, 0xFFFF}, //Occlusion Black Pixel Check Enable Buffer 1 Register 5
		{1, 0xD0AC, 0x0000, 0xFFFF}, //Occlusion Black Pixel Check Enable Buffer 1 Register 6
		{1, 0xD0AE, 0x0000, 0xFFFF}, //Occlusion Black Pixel Check Enable Buffer 1 Register 7
		{1, 0xD0B0, 0x0000, 0xFFFF}, //Occlusion Luminance Check Enable Buffer 1 Register 0
		{1, 0xD0B2, 0x0000, 0xFFFF}, //Occlusion Luminance Check Enable Buffer 1 Register 1
		{1, 0xD0B4, 0x0000, 0xFFFF}, //Occlusion Luminance Check Enable Buffer 1 Register 2
		{1, 0xD0B6, 0x0000, 0xFFFF}, //Occlusion Luminance Check Enable Buffer 1 Register 3
		{1, 0xD0B8, 0x0000, 0xFFFF}, //Occlusion Luminance Check Enable Buffer 1 Register 4
		{1, 0xD0BA, 0x0000, 0xFFFF}, //Occlusion Luminance Check Enable Buffer 1 Register 5
		{1, 0xD0BC, 0x0000, 0xFFFF}, //Occlusion Luminance Check Enable Buffer 1 Register 6
		{1, 0xD0BE, 0x0000, 0xFFFF}, //Occlusion Luminance Check Enable Buffer 1 Register 7
		{1, 0xD0C0, 0x0000, 0xFFFF}, //Occlusion Average Luminance Threshold Buffer 1 Register
		{1, 0xD0C2, 0x0000, 0xFFFF}, //Occlusion Black Pixel Ratio Threshold Buffer 1 Register
		{1, 0x0010, 0x0001, 0xFFFF}, //System Initialization Trigger Register
		{1, 0x0010, 0x0000, 0xFFFF}, //System Initialization Trigger Register

};
#endif

#if 0 // For Pattern Test 1280*720
TYEE_REG tyeeInitRegisterTable[]=
{
		//# REGISTER SEQUENCE - REGISTER(16)	VALUE(10)	MASK(16)	NAME
		{1, 0x0006,	0x0000,	0xFFFF},//	Scratch 0 Register
		{1, 0x0008,	0x0000,	0xFFFF},//	Scratch 1 Register
		{1, 0x000A,	0x0000,	0xFFFF},//	Scratch 2 Register
		{1, 0x000C,	0x0000,	0xFFFF},//	Scratch 3 Register
		{1, 0x0014,	0x0016,	0xFFFF},//	PLL Lock Time Register
		{1, 0x0016,	0x0276,	0xFFFF},//	DLL Lock Time Register
		{1, 0x0018,	0x0020,	0xFFFF},//	Rx Clock Detect Timeout Register
		{1, 0x001A,	0x0A4D,	0xFFFF},//	Input Vertical Sync Watchdog Register
		{1, 0x001C,	0x0A4D,	0xFFFF},//	Output Vertical Sync Watchdog Register
		{1, 0x001E,	0x1FFF,	0xFFFF},//	Output Horizontal Sync Watchdog Register
		{1, 0x1000,	0x0000,	0xFFFF},//	Clock Configuration Register
		{1, 0x1002,	0x0000,	0xFFFF},//	PLL Configuration Register 0
		{1, 0x1004,	0x0A22,	0xFFFF},//	PLL Configuration Register 1
		{1, 0x1006,	0x0A22,	0xFFFF},//	PLL Configuration Register 2
		{1, 0x100A,	0x0290,	0xFFFF},//	Spread Spectrum Clock Generator Configuration Register 0
		{1, 0x100C,	0x0290,	0xFFFF},//	Spread Spectrum Clock Generator Configuration Register 1
		{1, 0x2000,	0x0001,	0xFFFF},//	Self Test Pattern Register
		{1, 0x2002,	0x0500,	0xFFFF},//	Input Active Display Width Register
		{1, 0x2004,	0x02D0,	0xFFFF},//	Input Active Display Height Register
		{1, 0x2006,	0x0007,	0xFFFF},//	Input Polarity Register
		{1, 0x2008,	0x0500,	0xFFFF},//	Input Data Region Width Register
		{1, 0x200A,	0x02D0,	0xFFFF},//	Input Data Region Height Register
		{1, 0x200C,	0x0000,	0xFFFF},//	Input Data Region X Start Position Register
		{1, 0x200E,	0x0000,	0xFFFF},//	Input Data Region Y Start Position Register
		{1, 0x2010,	0x0044,	0xFFFF},//	OpenLDI Receiver Configuration Register
		{1, 0x2012,	0x0001,	0xFFFF},//	OpenLDI Receiver DLL Config Register
		{1, 0x3000,	0x0500,	0xFFFF},//	Output Active Width Register
		{1, 0x3002,	0x02D0,	0xFFFF},//	Output Active Height Register
		{1, 0x3004,	0x0672,	0xFFFF},//	Output Horizontal Total Register
		{1, 0x3006,	0x0104,	0xFFFF},//	Output Horizontal Active Display Start Position Register
		{1, 0x3008,	0x0028,	0xFFFF},//	Output Horizontal Sync Width Register
		{1, 0x300A,	0x0000,	0xFFFF},//	Output Horizontal Sync Start Position Register
		{1, 0x300C,	0x02EE,	0xFFFF},//	Output Vertical Total Register
		{1, 0x300E,	0x0019,	0xFFFF},//	Output Vertical Active Display Start Position Register
		{1, 0x3010,	0x0005,	0xFFFF},//	Output Vertical Sync Width Register
		{1, 0x3012,	0x0000,	0xFFFF},//	Output Vertical Sync Start Position Register
		{1, 0x3014,	0x0007,	0xFFFF},//	Output Polarity Register
		{1, 0x3016,	0x0000,	0xFFFF},//	Input/Output Sync Register
		{1, 0x3018,	0x0000,	0xFFFF},//	Input/Output Sync Horizontal Delay Register
		{1, 0x301A,	0x0004,	0xFFFF},//	Input/Output Sync Vertical Delay Register
		{1, 0x301C,	0x0000,	0xFFFF},//	Display Blank Register
		{1, 0x301E,	0xFFFF,	0xFFFF},//	Display Blank Color 0 Register
		{1, 0x3020,	0x0000,	0xFFFF},//	Display Blank Color 1 Register
		{1, 0x3022,	0x0010,	0xFFFF},//	OpenLDI Transmitter Configuration Register 0
		{1, 0x3024,	0x1440,	0xFFFF},//	OpenLDI Transmitter Configuration Register 1
		{1, 0x4000,	0x0000,	0xFFFF},//	Invalid Color 1 Register
		{1, 0x4002,	0x00FF,	0xFFFF},//	Invalid Color 2 Register
		{1, 0x4004,	0x0003,	0xFFFF},//	Interpolation Type Register
		{1, 0x4006,	0x0003,	0xFFFF},//	Output Line Delay Register
		{1, 0x4008,	0x0000,	0xFFFF},//	Non-AR Region 0 X Start Register
		{1, 0x400A,	0x0000,	0xFFFF},//	Non-AR Region 0 Y Start Register
		{1, 0x400C,	0x0000,	0xFFFF},//	Non-AR Region 0 Width Register
		{1, 0x400E,	0x0000,	0xFFFF},//	Non-AR Region 0 Height Register
		{1, 0x4010,	0x0000,	0xFFFF},//	Non-AR Region 1 X Start Register
		{1, 0x4012,	0x0000,	0xFFFF},//	Non-AR Region 1 Y Start Register
		{1, 0x4014,	0x0000,	0xFFFF},//	Non-AR Region 1 Width Register
		{1, 0x4016,	0x0000,	0xFFFF},//	Non-AR Region 1 Height Register
		{1, 0x5000,	0xD9A5,	0xFFFF},//	Polynominal Coefficient Buffer Select Register
		{1, 0x5004,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A0 Register 0
		{1, 0x5006,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A0 Register 1
		{1, 0x5008,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A1 Register 0
		{1, 0x500A,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A1 Register 1
		{1, 0x500C,	0x8000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A2 Register 0
		{1, 0x500E,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A2 Register 1
		{1, 0x5010,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A3 Register 0
		{1, 0x5012,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A3 Register 1
		{1, 0x5014,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A4 Register 0
		{1, 0x5016,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A4 Register 1
		{1, 0x5018,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A5 Register 0
		{1, 0x501A,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A5 Register 1
		{1, 0x501C,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A6 Register 0
		{1, 0x501E,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A6 Register 1
		{1, 0x5020,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A7 Register 0
		{1, 0x5022,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A7 Register 1
		{1, 0x5024,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A8 Register 0
		{1, 0x5026,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A8 Register 1
		{1, 0x5028,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A9 Register 0
		{1, 0x502A,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A9 Register 1
		{1, 0x502C,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A10 Register 0
		{1, 0x502E,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A10 Register 1
		{1, 0x5030,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A11 Register 0
		{1, 0x5032,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A11 Register 1
		{1, 0x5034,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A12 Register 0
		{1, 0x5036,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A12 Register 1
		{1, 0x5038,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A13 Register 0
		{1, 0x503A,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A13 Register 1
		{1, 0x503C,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A14 Register 0
		{1, 0x503E,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 A14 Register 1
		{1, 0x5040,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B0 Register 0
		{1, 0x5042,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B0 Register 1
		{1, 0x5044,	0x8000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B1 Register 0
		{1, 0x5046,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B1 Register 1
		{1, 0x5048,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B2 Register 0
		{1, 0x504A,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B2 Register 1
		{1, 0x504C,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B3 Register 0
		{1, 0x504E,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B3 Register 1
		{1, 0x5050,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B4 Register 0
		{1, 0x5052,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B4 Register 1
		{1, 0x5054,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B5 Register 0
		{1, 0x5056,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B5 Register 1
		{1, 0x5058,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B6 Register 0
		{1, 0x505A,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B6 Register 1
		{1, 0x505C,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B7 Register 0
		{1, 0x505E,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B7 Register 1
		{1, 0x5060,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B8 Register 0
		{1, 0x5062,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B8 Register 1
		{1, 0x5064,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B9 Register 0
		{1, 0x5066,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B9 Register 1
		{1, 0x5068,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B10 Register 0
		{1, 0x506A,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B10 Register 1
		{1, 0x506C,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B11 Register 0
		{1, 0x506E,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B11 Register 1
		{1, 0x5070,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B12 Register 0
		{1, 0x5072,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B12 Register 1
		{1, 0x5074,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B13 Register 0
		{1, 0x5076,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B13 Register 1
		{1, 0x5078,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B14 Register 0
		{1, 0x507A,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 0 B14 Register 1
		{1, 0x6000,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A0 Register 0
		{1, 0x6002,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A0 Register 1
		{1, 0x6004,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A1 Register 0
		{1, 0x6006,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A1 Register 1
		{1, 0x6008,	0x8000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A2 Register 0
		{1, 0x600A,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A2 Register 1
		{1, 0x600C,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A3 Register 0
		{1, 0x600E,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A3 Register 1
		{1, 0x6010,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A4 Register 0
		{1, 0x6012,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A4 Register 1
		{1, 0x6014,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A5 Register 0
		{1, 0x6016,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A5 Register 1
		{1, 0x6018,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A6 Register 0
		{1, 0x601A,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A6 Register 1
		{1, 0x601C,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A7 Register 0
		{1, 0x601E,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A7 Register 1
		{1, 0x6020,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A8 Register 0
		{1, 0x6022,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A8 Register 1
		{1, 0x6024,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A9 Register 0
		{1, 0x6026,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A9 Register 1
		{1, 0x6028,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A10 Register 0
		{1, 0x602A,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A10 Register 1
		{1, 0x602C,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A11 Register 0
		{1, 0x602E,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A11 Register 1
		{1, 0x6030,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A12 Register 0
		{1, 0x6032,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A12 Register 1
		{1, 0x6034,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A13 Register 0
		{1, 0x6036,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A13 Register 1
		{1, 0x6038,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A14 Register 0
		{1, 0x603A,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 A14 Register 1
		{1, 0x603C,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B0 Register 0
		{1, 0x603E,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B0 Register 1
		{1, 0x6040,	0x8000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B1 Register 0
		{1, 0x6042,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B1 Register 1
		{1, 0x6044,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B2 Register 0
		{1, 0x6046,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B2 Register 1
		{1, 0x6048,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B3 Register 0
		{1, 0x604A,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B3 Register 1
		{1, 0x604C,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B4 Register 0
		{1, 0x604E,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B4 Register 1
		{1, 0x6050,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B5 Register 0
		{1, 0x6052,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B5 Register 1
		{1, 0x6054,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B6 Register 0
		{1, 0x6056,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B6 Register 1
		{1, 0x6058,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B7 Register 0
		{1, 0x605A,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B7 Register 1
		{1, 0x605C,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B8 Register 0
		{1, 0x605E,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B8 Register 1
		{1, 0x6060,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B9 Register 0
		{1, 0x6062,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B9 Register 1
		{1, 0x6064,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B10 Register 0
		{1, 0x6066,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B10 Register 1
		{1, 0x6068,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B11 Register 0
		{1, 0x606A,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B11 Register 1
		{1, 0x606C,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B12 Register 0
		{1, 0x606E,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B12 Register 1
		{1, 0x6070,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B13 Register 0
		{1, 0x6072,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B13 Register 1
		{1, 0x6074,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B14 Register 0
		{1, 0x6076,	0x0000,	0xFFFF},//	Polynominal Coefficient Buffer 1 B14 Register 1
		{1, 0x7000,	0xD9A5,	0xFFFF},//	Global Transform Coefficient Buffer Select Register
		{1, 0x7004,	0x8000,	0xFFFF},//	Global Transform Coefficient Buffer 0 A11 Register 0
		{1, 0x7006,	0x0000,	0xFFFF},//	Global Transform Coefficient Buffer 0 A11 Register 1
		{1, 0x7008,	0x0000,	0xFFFF},//	Global Transform Coefficient Buffer 0 A12 Register
		{1, 0x700A,	0x0000,	0xFFFF},//	Global Transform Coefficient Buffer 0 A13 Register
		{1, 0x700C,	0x0000,	0xFFFF},//	Global Transform Coefficient Buffer 0 A21 Register
		{1, 0x700E,	0x8000,	0xFFFF},//	Global Transform Coefficient Buffer 0 A22 Register 0
		{1, 0x7010,	0x0000,	0xFFFF},//	Global Transform Coefficient Buffer 0 A22 Register 1
		{1, 0x7012,	0x0000,	0xFFFF},//	Global Transform Coefficient Buffer 0 A23 Register
		{1, 0x7014,	0x8000,	0xFFFF},//	Global Transform Coefficient Buffer 1 A11 Register 0
		{1, 0x7016,	0x0000,	0xFFFF},//	Global Transform Coefficient Buffer 1 A11 Register 1
		{1, 0x7018,	0x0000,	0xFFFF},//	Global Transform Coefficient Buffer 1 A12 Register
		{1, 0x701A,	0x0000,	0xFFFF},//	Global Transform Coefficient Buffer 1 A13 Register
		{1, 0x701C,	0x0000,	0xFFFF},//	Global Transform Coefficient Buffer 1 A21 Register
		{1, 0x701E,	0x8000,	0xFFFF},//	Global Transform Coefficient Buffer 1 A22 Register 0
		{1, 0x7020,	0x0000,	0xFFFF},//	Global Transform Coefficient Buffer 1 A22 Register 1
		{1, 0x7022,	0x0000,	0xFFFF},//	Global Transform Coefficient Buffer 1 A23 Register
		{1, 0x7024,	0x0000,	0xFFFF},//	Global Transform Coefficient CRC Register
		{1, 0x7026,	0x7E8D,	0xFFFF},//	Global Transform Coefficient Buffer 0 CRC Register
		{1, 0x7028,	0x7E8D,	0xFFFF},//	Global Transform Coefficient Buffer 1 CRC Register
		{1, 0x702A,	0x0000,	0xFFFF},//	Global Transform Matrix Calculated CRC Register
		{1, 0x8000,	0xD9A5,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer Select Register
		{1, 0x8004,	0x8000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A11 Register 0
		{1, 0x8006,	0x0000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A11 Register 1
		{1, 0x8008,	0x0000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A12 Register
		{1, 0x800A,	0x0000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A13 Register
		{1, 0x800C,	0x0000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A21 Register
		{1, 0x800E,	0x8000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A22 Register 0
		{1, 0x8010,	0x0000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A22 Register 1
		{1, 0x8012,	0x0000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A23 Register
		{1, 0x8014,	0x8000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A11 Register 0
		{1, 0x8016,	0x0000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A11 Register 1
		{1, 0x8018,	0x0000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A12 Register
		{1, 0x801A,	0x0000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A13 Register
		{1, 0x801C,	0x0000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A21 Register
		{1, 0x801E,	0x8000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A22 Register 0
		{1, 0x8020,	0x0000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A22 Register 1
		{1, 0x8022,	0x0000,	0xFFFF},//	Warp Local Transform Matrix Coefficient Buffer 0 A23 Register
		{1, 0x8026,	0x0000,	0xFFFF},//	Warp Local Transform Update Register
		{1, 0x8028,	0x0000,	0xFFFF},//	Warp Local Transform Coefficient CRC Register
		{1, 0x802A,	0x7E8D,	0xFFFF},//	Warp Local Transform Coefficient Buffer 0 CRC Register
		{1, 0x802C,	0x7E8D,	0xFFFF},//	Warp Local Transform Coefficient Buffer 1 CRC Register
		{1, 0x802E,	0x0000,	0xFFFF},//	Warp Local Transform Coefficient Calculated CRC Register
		{1, 0x9000,	0x0000,	0xFFFF},//	GPIO Configuration Register
		{1, 0x9002,	0x0000,	0xFFFF},//	GPIO Output Control Register
		{1, 0x900E,	0x0000,	0xFFFF},//	Interrupt IRQ 0 Control Register 0
		{1, 0x9010,	0x0000,	0xFFFF},//	Interrupt IRQ 0 Control Register 1
		{1, 0x9014,	0x0000,	0xFFFF},//	Error Blank Control 0 Register
		{1, 0x9016,	0x0000,	0xFFFF},//	Error Blank Control 1 Register
		{1, 0x9018,	0x0000,	0xFFFF},//	Blinding Detection Enable Register
		{1, 0x901A,	0x1326,	0xFFFF},//	Blinding Detection Coefficient Register 0
		{1, 0x901C,	0x0007,	0xFFFF},//	Blinding Detection Coefficient Register 1
		{1, 0x901E,	0x0000,	0xFFFF},//	Blinding Threshold 1 Register 0
		{1, 0x9020,	0x0000,	0xFFFF},//	Blinding Threshold 1 Register 1
		{1, 0x9022,	0x0000,	0xFFFF},//	Blinding Threshold 2 Register 0
		{1, 0x9024,	0x0000,	0xFFFF},//	Blinding Threshold 2 Register 1
		{1, 0x9026,	0x0000,	0xFFFF},//	Blinding Threshold Register
		{1, 0x902C,	0x0001,	0xFFFF},//	TBLEN Configuration Register
		{1, 0x902E,	0x0000,	0xFFFF},//	TBLEN Trigger and Status Register
		{1, 0xA000,	0xD9A5,	0xFFFF},//	Register CRC Enable Register
		{1, 0xA002,	0x0000,	0xFFFF},//	Register CRC Method Register
		{1, 0xA004,	0xB2BE,	0xFFFF},//	Register CRC Expected Register
		{1, 0xA008,	0x0000,	0xFFFF},//	Input Video Data CRC Enable Register
		{1, 0xA00A,	0x0230,	0xFFFF},//	Input Video CRC Region Width Register
		{1, 0xA00C,	0x0118,	0xFFFF},//	Input Video CRC Region Height Register
		{1, 0xA00E,	0x0000,	0xFFFF},//	Input Video CRC Region X Start Position Register
		{1, 0xA010,	0x0000,	0xFFFF},//	Input Video CRC Region Y Start Position Register
		{1, 0xA012,	0x017C,	0xFFFF},//	Embedded CRC Value Location Register
		{1, 0xA014,	0x00FF,	0xFFFF},//	Image Freeze Detection Threshold Register
		{1, 0xA022,	0x0000,	0xFFFF},//	Output Video Data CRC Enable Register
		{1, 0xA024,	0x0000,	0xFFFF},//	Output Video Data Freeze Detect Count Register
		{1, 0xA026,	0x0000,	0xFFFF},//	Input Data Region Expected CRC Register 0
		{1, 0xA028,	0x0000,	0xFFFF},//	Input Data Region Expected CRC Register 1
		{1, 0xB000,	0x0000,	0xFFFF},//	Warp Polynominal Line Buffer Check Register
		{1, 0xB002,	0x0000,	0xFFFF},//	Warp Polynominal CRC Register
		{1, 0xB004,	0x4635,	0xFFFF},//	Warp Polynominal Buffer 0 CRC 0 Register
		{1, 0xB006,	0x0000,	0xFFFF},//	Warp Polynominal Buffer 0 CRC 1 Register
		{1, 0xB008,	0x4CB5,	0xFFFF},//	Warp Polynominal Buffer 1 CRC 0 Register
		{1, 0xB00A,	0x0000,	0xFFFF},//	Warp Polynominal Buffer 1 CRC 1 Register
		{1, 0xC000,	0x0000,	0xFFFF},//	Histogram Enable Register
		{1, 0xC002,	0x0000,	0xFFFF},//	Histogram Check Region Width Register
		{1, 0xC004,	0x0000,	0xFFFF},//	Histogram Check Region X Register
		{1, 0xC006,	0x0000,	0xFFFF},//	Histogram Check Region Y Register
		{1, 0xC008,	0x0000,	0xFFFF},//	Histogram Check Region Height Register
		{1, 0xC00A,	0x0000,	0xFFFF},//	Histogram Threshold Inside IDR Register 0
		{1, 0xC00C,	0x0000,	0xFFFF},//	Histogram Threshold Inside IDR Register 1
		{1, 0xC00E,	0x0000,	0xFFFF},//	Histogram Threshold Outside IDR Register 0
		{1, 0xC010,	0x0000,	0xFFFF},//	Histogram Threshold Outside IDR Register 1
		{1, 0xD000,	0xD9A5,	0xFFFF},//	Occlusion Buffer Select Register
		{1, 0xD004,	0x0000,	0xFFFF},//	Occlusion Buffer CRC Register
		{1, 0xD006,	0x0000,	0xFFFF},//	Occlusion Buffer 0 CRC Register
		{1, 0xD008,	0x0000,	0xFFFF},//	Occlusion Buffer 1 CRC Register
		{1, 0xD00E,	0x1326,	0xFFFF},//	Occlusion Coefficient Register 0
		{1, 0xD010,	0x0007,	0xFFFF},//	Occlusion Coefficient Register 1
		{1, 0xD012,	0x0001,	0xFFFF},//	Occlusion Threshold Register
		{1, 0xD014,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 0
		{1, 0xD016,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 1
		{1, 0xD018,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 2
		{1, 0xD01A,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 3
		{1, 0xD01C,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 4
		{1, 0xD01E,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 5
		{1, 0xD020,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 6
		{1, 0xD022,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 7
		{1, 0xD024,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 8
		{1, 0xD026,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 9
		{1, 0xD028,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 10
		{1, 0xD02A,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 11
		{1, 0xD02C,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 12
		{1, 0xD02E,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 13
		{1, 0xD030,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 14
		{1, 0xD032,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 0 Register 15
		{1, 0xD034,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 0 Register 0
		{1, 0xD036,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 0 Register 1
		{1, 0xD038,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 0 Register 2
		{1, 0xD03A,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 0 Register 3
		{1, 0xD03C,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 0 Register 4
		{1, 0xD03E,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 0 Register 5
		{1, 0xD040,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 0 Register 6
		{1, 0xD042,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 0 Register 7
		{1, 0xD044,	0x3232,	0xFFFF},//	Occlusion Color Threshold Buffer 0 Register 0
		{1, 0xD046,	0x0032,	0xFFFF},//	Occlusion Color Threshold Buffer 0 Register 1
		{1, 0xD048,	0x0000,	0xFFFF},//	Occlusion Black Pixel Detection Buffer 0 Register 0
		{1, 0xD04A,	0x0000,	0xFFFF},//	Occlusion Black Pixel Detection Buffer 0 Register 1
		{1, 0xD04C,	0x0000,	0xFFFF},//	Occlusion Black Pixel Detection Buffer 0 Register 2
		{1, 0xD04E,	0x0000,	0xFFFF},//	Occlusion Black Pixel Detection Buffer 0 Register 3
		{1, 0xD050,	0x0000,	0xFFFF},//	Occlusion Black Pixel Detection Buffer 0 Register 4
		{1, 0xD052,	0x0000,	0xFFFF},//	Occlusion Black Pixel Detection Buffer 0 Register 5
		{1, 0xD054,	0x0000,	0xFFFF},//	Occlusion Black Pixel Detection Buffer 0 Register 6
		{1, 0xD056,	0x0000,	0xFFFF},//	Occlusion Black Pixel Detection Buffer 0 Register 7
		{1, 0xD058,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 0 Register 0
		{1, 0xD05A,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 0 Register 1
		{1, 0xD05C,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 0 Register 2
		{1, 0xD05E,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 0 Register 3
		{1, 0xD060,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 0 Register 4
		{1, 0xD062,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 0 Register 5
		{1, 0xD064,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 0 Register 6
		{1, 0xD066,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 0 Register 7
		{1, 0xD068,	0x0200,	0xFFFF},//	Occlusion Average Luminance Threshold Buffer 0 Register
		{1, 0xD06A,	0x0200,	0xFFFF},//	Occlusion Black Pixel Ratio Threshold Buffer 0 Register
		{1, 0xD06C,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 0
		{1, 0xD06E,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 1
		{1, 0xD070,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 2
		{1, 0xD072,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 3
		{1, 0xD074,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 4
		{1, 0xD076,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 5
		{1, 0xD078,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 6
		{1, 0xD07A,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 7
		{1, 0xD07C,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 8
		{1, 0xD07E,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 9
		{1, 0xD080,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 10
		{1, 0xD082,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 11
		{1, 0xD084,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 12
		{1, 0xD086,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 13
		{1, 0xD088,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 14
		{1, 0xD08A,	0x0000,	0xFFFF},//	Occlusion Column Width Buffer 1 Register 15
		{1, 0xD08C,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 1 Register 0
		{1, 0xD08E,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 1 Register 1
		{1, 0xD090,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 1 Register 2
		{1, 0xD092,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 1 Register 3
		{1, 0xD094,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 1 Register 4
		{1, 0xD096,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 1 Register 5
		{1, 0xD098,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 1 Register 6
		{1, 0xD09A,	0x0000,	0xFFFF},//	Occlusion Row Height Buffer 1 Register 7
		{1, 0xD09C,	0x0000,	0xFFFF},//	Occlusion Color Threshold Buffer 1 Register 0
		{1, 0xD09E,	0x0000,	0xFFFF},//	Occlusion Color Threshold Buffer 1 Register 1
		{1, 0xD0A0,	0x0000,	0xFFFF},//	Occlusion Black Pixel Check Enable Buffer 1 Register 0
		{1, 0xD0A2,	0x0000,	0xFFFF},//	Occlusion Black Pixel Check Enable Buffer 1 Register 1
		{1, 0xD0A4,	0x0000,	0xFFFF},//	Occlusion Black Pixel Check Enable Buffer 1 Register 2
		{1, 0xD0A6,	0x0000,	0xFFFF},//	Occlusion Black Pixel Check Enable Buffer 1 Register 3
		{1, 0xD0A8,	0x0000,	0xFFFF},//	Occlusion Black Pixel Check Enable Buffer 1 Register 4
		{1, 0xD0AA,	0x0000,	0xFFFF},//	Occlusion Black Pixel Check Enable Buffer 1 Register 5
		{1, 0xD0AC,	0x0000,	0xFFFF},//	Occlusion Black Pixel Check Enable Buffer 1 Register 6
		{1, 0xD0AE,	0x0000,	0xFFFF},//	Occlusion Black Pixel Check Enable Buffer 1 Register 7
		{1, 0xD0B0,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 1 Register 0
		{1, 0xD0B2,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 1 Register 1
		{1, 0xD0B4,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 1 Register 2
		{1, 0xD0B6,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 1 Register 3
		{1, 0xD0B8,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 1 Register 4
		{1, 0xD0BA,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 1 Register 5
		{1, 0xD0BC,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 1 Register 6
		{1, 0xD0BE,	0x0000,	0xFFFF},//	Occlusion Luminance Check Enable Buffer 1 Register 7
		{1, 0xD0C0,	0x0000,	0xFFFF},//	Occlusion Average Luminance Threshold Buffer 1 Register
		{1, 0xD0C2,	0x0000,	0xFFFF},//	Occlusion Black Pixel Ratio Threshold Buffer 1 Register
		{1, 0x0010,	0x0001,	0xFFFF},//	System Initialization Trigger Register
		//{1, 0x0010,	0x0000,	0xFFFF},//	System Initialization Trigger Register

};
#endif

int tyeeDelayMs(unsigned short Ms)
{
	while(Ms--)
	{
		int i=100;
		while(i--)
		{
			asm("nop");
			asm("nop");
			asm("nop");
			asm("nop");

			asm("nop");
			asm("nop");
			asm("nop");
			asm("nop");

			asm("nop");
			asm("nop");
		}
	}

	return 0;
}

int tyeeReadRegister(unsigned short Register, unsigned short * Value)
{
	unsigned char snddata[5];
	unsigned char rcvdata[2];

	snddata[0] = 0xA5; //cmd
	snddata[1] = (unsigned char)(Register); //addl
	snddata[2] = (unsigned char)(Register  >> 8); //addh
	snddata[3] = 0x00; //pad1
	snddata[4] = 0x00; //pad2


	rcvdata[0] = 0;//datal
	rcvdata[1] = 0;//datah

	/* Receive */
	{
		/// Assert SPIA CH.0.
		c17assertSpiaSs(0);

		/// Receive data.
		c17sendSpiaData(0, snddata, 5);
		c17rcvSpiaData(0, rcvdata, 2);

		/// Negate SPIA CH.0.
		c17negateSpiaSs(0);
	}

	*Value = ((unsigned short)rcvdata[1] << 8) | (unsigned short)rcvdata[0];

	return 1;
}

int tyeeWriteRegister(unsigned short Register, unsigned short Value)
{
	unsigned char snddata[5];

	snddata[0] = 0x69; //cmd
	snddata[1] = (unsigned char)(Register); //addl
	snddata[2] = (unsigned char)(Register  >> 8); //addh
	snddata[3] = (unsigned char)(Value); //data1
	snddata[4] = (unsigned char)(Value  >> 8); //datah


	/* Receive */
	{
		/// Assert SPIA CH.0.
		c17assertSpiaSs(0);

		/// Receive data.
		c17sendSpiaData(0, snddata, 5);

		/// Negate SPIA CH.0.
		c17negateSpiaSs(0);
	}

	return 1;
}

int tyeeDumpInitRegister(TYEE_REG * InitRegisters, unsigned short Count)
{
	int ret;

	TYEE_REG * ptable;
	unsigned short count;

	if(InitRegisters)
	{
		ptable = InitRegisters;
		count = Count;
	}
	else
	{
		ptable = tyeeInitRegisterTable;
		count = sizeof(tyeeInitRegisterTable)/sizeof(TYEE_REG);
	}

	while(count--)
	{
		ret = 0;
		if(ptable->Mode == 0)
		{
			unsigned short value;

			ret = 0;
			value = 0;
			ret = tyeeReadRegister(ptable->Register,&value);
			if(!ret)
			{
				return 0;
			}

			if((value & ptable->Mask) != ptable->Value)
			{
				return 0;
			}
		}
		else if(ptable->Mode == 1)
		{
			ret = 0;
			ret = tyeeReadRegister(ptable->Register,&ptable->Value);
			if(!ret)
			{
				return 0;
			}
		}
		else if(ptable->Mode == 2)
		{
			tyeeDelayMs(ptable->Value);
		}

		ptable++;
	}

	return 1;
}

int tyeeInit(TYEE_REG * InitRegisters, unsigned short Count)
{
	int ret;

	TYEE_REG * ptable;
	unsigned short count;

	if(InitRegisters)
	{
		ptable = InitRegisters;
		count = Count;
	}
	else
	{
		ptable = tyeeInitRegisterTable;
		count = sizeof(tyeeInitRegisterTable)/sizeof(TYEE_REG);
	}

	while(count--)
	{
		ret = 0;
		if(ptable->Mode == 0)
		{
			unsigned short value;

			ret = 0;
			value = 0;
			ret = tyeeReadRegister(ptable->Register,&value);
			if(!ret)
			{
				return 0;
			}

			if((value & ptable->Mask) != ptable->Value)
			{
				return 0;
			}
		}
		else if(ptable->Mode == 1)
		{
			ret = 0;
			ret = tyeeWriteRegister(ptable->Register,ptable->Value & ptable->Mask);
			if(!ret)
			{
				return 0;
			}
		}
		else if(ptable->Mode == 2)
		{
			tyeeDelayMs(ptable->Value);
		}

		ptable++;
	}

	return 1;
}


int tyeeTest(void)
{
	unsigned short pcode = 0;

	tyeeReadRegister(0x0002,&pcode);

	if(pcode == 0x0065)
	{
		tyeeWriteRegister(0x0008,0x1234);
		tyeeReadRegister(0x0008,&pcode);

		if(pcode == 0x1234)
		{
			tyeeInit(0,0);
			return 1;
		}
	}
	return 0
}

