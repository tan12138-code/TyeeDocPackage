/*
 * tyeespi.h
 *
 *  Created on: 2022-1-13
 *      Author: ECCnorman
 */

#ifndef TYEESPI_H_
#define TYEESPI_H_

typedef struct
{
	unsigned short Mode;
	unsigned short Register;
	unsigned short Value;
	unsigned short Mask;
}TYEE_REG;

int tyeeReadRegister(unsigned short Register, unsigned short * Value);
int tyeeWriteRegister(unsigned short Register, unsigned short Value);
int tyeeInit(TYEE_REG * InitRegisters, unsigned short count);
int tyeeDumpInitRegister(TYEE_REG * InitRegisters, unsigned short Count);

#endif /* TYEESPI_H_ */
