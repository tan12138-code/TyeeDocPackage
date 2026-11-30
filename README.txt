注意：
1. 此TYEE_DOC_PACKAGE目录下包含有“官方”字样的是官方发布的内容。其它皆为Demo级别的内容，我们不保证这些内容的正确性。
2. 此TYEE_DOC_PACKAGE目录下包含的所有代码（包括C语言的，Python语言的，XML类型的，其他类型），我们不保证这些内容的正确性，它们只是做为EPSON（中国）demo演示的用途，它们不是为量产产品设计的，请不要直接使用于任何正式产品中。


此TYEE_DOC_PACKAGE下一共有5个目录：
1. S2D13V42标定工具
2. S2D13V42初始化Demo
3. S2D13V42官方工具
4. S2D13V42官方手册
5. S2D13V42评估板相关

下面是目录下的内容：

S2D13V42评估板相关
	|______TYEEV01 EVA Board V02.pdf
		// 评估板手册。请注意它可能更新。此手册为V02版本。
	|______S2D13V42(TYEE)的调试.pdf
		// 调试硬件的文档。是调试V42很好的开始。

S2D13V42标定工具
	|______S2D13V42_Calibration_Examples.zip 
		// 标定工具demo Python原代码。
	|______S2D13V42_Calibration_Examples.pdf 
		// 标定工具的文档，此文档也存在于S2D13V42_Calibration_Examples.zip。
	|______TYEE Python demo运行环境.txt
		// TYEE Python demo运行环境.txt，如何安装Python环境的说明。
		// 虽然S2D13V42_Calibration_Examples.pdf里也有环境的说明，但是建议请以此文档为准。

S2D13V42初始化Demo
	|______tyee_c_init_simple_examples
		// 一个简单的C语言初始化例子。
	|______tyee_python_examples_Nov18
		// Python语言的代码例子。		
	|______tyee_xml_examples_Nov18
		// XML代码例子。此例子采用SPI接口，里面有具体的命令字节。

S2D13V42官方工具
	|______S2D13V42_Coefficient_and_Output_Line_Delay_Computation_Spreadsheet_v0.4.xlsx
		// 多包含：项式矫正系数的计算工具。Local、Global Transform的计算工具。同步寄存器的计算工具。
	|______S2D13V42_PLL_Configuration_Spreadsheet_v0.5.xlsx
		// PLL的计算。
	|______xc7ag001.d01.0 (S2D13V42 Polynomial Coefficient Application Note Rev 1.0).pdf
		// 多项式的计算方法。
	|______xc7ag002.d01.1 (S2D13V42 Setting Output Line Delay Application Note Rev. 1.1).pdf
		// 同步寄存器的计算方法。

S2D13V42官方手册
	|______xc7aa001.d01.1 S2D13V42_Tyee_Hardware_Spec_Rev_1.1.pdf
		// 手册。请注意它可能更新。此手册为1.1版本。


完。
