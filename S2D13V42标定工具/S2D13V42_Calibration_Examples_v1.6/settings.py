'''
settings.py
This class loads settings.ini and provides easier access to those settings.
©SEIKO EPSON CORPORATION 2023. All rights reserved.
'''




import configparser
from   core_functions import *




class Settings:


    settings_ini = "baseline_settings.ini"




    def __init__( self, verbose:bool=False ):
        #
        #  Load settings ini file.
        #

        if verbose:
            print( f"\n Loading {self.settings_ini}" )

        self.sconfig = configparser.ConfigParser( inline_comment_prefixes=(";",) )
        filesread = self.sconfig.read( self.settings_ini )
        if len(filesread) == 0:
            exit( f"\nERROR: Unable to open {self.settings_ini}!" )

        self.dot = self.Dot( )
        self.dot.cols           = self.getint( "dot", "cols" )
        self.dot.rows           = self.getint( "dot", "rows" )
        self.dot.size           = self.getint( "dot", "size" )
        self.dot.threshold      = self.getint( "dot", "threshold" )
        self.dot.xscale         = self.getfloat( "dot", "xscale" )
        self.dot.yscale         = self.getfloat( "dot", "yscale" )
        self.dot.threshold_used = self.dot.threshold
        self.dot.xscale_used    = self.dot.xscale
        self.dot.yscale_used    = self.dot.yscale

        if self.dot.cols<3 or (self.dot.cols&1)==0:
            exit( f"ERROR: cols={self.dot.cols} is invalid, it must be odd and larger than 3!" )
        if self.dot.rows<3 or (self.dot.rows&1)==0:
            exit( f"ERROR: rows={self.dot.rows} is invalid, it must be odd and larger than 3!" )
        if self.dot.size<1 or (self.dot.size&1)==0:
            exit( f"ERROR: dotsize={self.dot.size} is invalid, it must be odd and larger than 0!" )
        if self.dot.threshold<16 or self.dot.threshold>255:
            exit( f"ERROR: Invalid threshold value '{self.dot.threshold}', must be a value between 16 and 255!" )
        if self.dot.xscale<0.0 or self.dot.xscale>2.0 or self.dot.yscale<0.0 or self.dot.yscale>2.0:
            exit( f"ERROR: Invalid scaling factors '{self.dot.xscale},{self.dot.yscale}', must be >=0.0 and <=2.0!" )

        self.clocks = self.Clocks( )
        self.clocks.clktx = self.getint( "clocks", "clktx" )
        self.clocks.clkrx = self.getint( "clocks", "clkrx" )

        self.input = self.Input( )
        self.input.width       = self.getint( "input display", "width" )
        self.input.height      = self.getint( "input display", "height" )
        self.input.htotal      = self.getint( "input display", "htotal" )
        self.input.vtotal      = self.getint( "input display", "vtotal" )
        self.input.hfrontporch = self.getint( "input display", "hfrontporch" )
        self.input.vbackporch  = self.getint( "input display", "vbackporch" )
        self.input.vsyncwidth  = self.getint( "input display", "vsyncwidth" )

        self.idr = self.IDR( )
        self.idr.xstart = self.getint( "input display region", "xstart" )
        self.idr.ystart = self.getint( "input display region", "ystart" )
        self.idr.width  = self.getint( "input display region", "width" )
        self.idr.height = self.getint( "input display region", "height" )

        if self.idr.width == 0:
            self.idr.width = self.input.width
        if self.idr.height == 0:
            self.idr.height = self.input.height
        if self.idr.xstart+self.idr.width > self.input.width:
            exit( f"ERROR: IDR xstart ({self.idr.xstart}) + IDR width ({self.idr.width}) cannot exceed input width ({self.input.width})!" )
        if self.idr.ystart+self.idr.height > self.input.height:
            exit( f"ERROR: IDR ystart ({self.idr.ystart}) + IDR height ({self.idr.height}) cannot exceed input height ({self.input.height})!" )

        self.output = self.Output( )
        self.output.width      = self.getint( "output display", "width" )
        self.output.height     = self.getint( "output display", "height" )
        self.output.htotal     = self.getint( "output display", "htotal" )
        self.output.hbackporch = self.getint( "output display", "hbackporch" )
        self.output.vbackporch = self.getint( "output display", "vbackporch" )
        self.output.hsyncwidth = self.getint( "output display", "hsyncwidth" )
        self.output.vsyncwidth = self.getint( "output display", "vsyncwidth" )

        self.odr = self.ODR( )
        self.odr.xstart = self.getint( "output display region", "xstart" )
        self.odr.ystart = self.getint( "output display region", "ystart" )
        self.odr.width  = self.getint( "output display region", "width" )
        self.odr.height = self.getint( "output display region", "height" )

        if self.odr.width == 0:
            self.odr.width = self.output.width
        if self.odr.height == 0:
            self.odr.height = self.output.height
        if self.odr.xstart+self.odr.width > self.output.width:
            exit( f"ERROR: ODR xstart ({self.odr.xstart}) + ODR width ({self.odr.width}) cannot exceed output width ({self.output.width})!" )
        if self.odr.ystart+self.odr.height > self.output.height:
            exit( f"ERROR: ODR ystart ({self.odr.ystart}) + ODR height ({self.odr.height}) cannot exceed output height ({self.output.height})!" )

        self.nonar = self.NonAR( )
        self.nonar.region0xstart = self.getint( "non-ar", "region0xstart" )
        self.nonar.region0ystart = self.getint( "non-ar", "region0ystart" )
        self.nonar.region0width  = self.getint( "non-ar", "region0width" )
        self.nonar.region0height = self.getint( "non-ar", "region0height" )
        self.nonar.region1xstart = self.getint( "non-ar", "region1xstart" )
        self.nonar.region1ystart = self.getint( "non-ar", "region1ystart" )
        self.nonar.region1width  = self.getint( "non-ar", "region1width" )
        self.nonar.region1height = self.getint( "non-ar", "region1height" )

        self.coeff = self.PolynomialCoefficients( )
        self.coeff.buffer = self.getint( "polynomial coefficients", "buffer" )

        self.gt = self.GlobalTransform( )
        self.gt.a11 = self.getfloat( "global transform", "a11" )
        self.gt.a12 = self.getfloat( "global transform", "a12" )
        self.gt.a13 = self.getfloat( "global transform", "a13" )
        self.gt.a21 = self.getfloat( "global transform", "a21" )
        self.gt.a22 = self.getfloat( "global transform", "a22" )
        self.gt.a23 = self.getfloat( "global transform", "a23" )

        self.lt = self.LocalTransform( )
        self.lt.a11 = self.getfloat( "local transform", "a11" )
        self.lt.a12 = self.getfloat( "local transform", "a12" )
        self.lt.a13 = self.getfloat( "local transform", "a13" )
        self.lt.a21 = self.getfloat( "local transform", "a21" )
        self.lt.a22 = self.getfloat( "local transform", "a22" )
        self.lt.a23 = self.getfloat( "local transform", "a23" )

        self.warp = self.Warp( )
        self.warp.pixelinterpolation = self.getint( "warp", "pixelinterpolation" )
        self.warp.invalidr = self.getint( "warp", "invalidr" )
        self.warp.invalidg = self.getint( "warp", "invalidg" )
        self.warp.invalidb = self.getint( "warp", "invalidb" )

        self.transform_order = []
        self.transform_value = []
        if self.sconfig.has_section("manual transforms"):
            for t in self.sconfig.items("manual transforms"):
                self.transform_order.append( Transform[t[0]] )
                self.transform_value.append( float(t[1]) )




    def save( self, verbose:bool=False ):
        #
        #  Save settings ini file.
        #

        if verbose:
            print( f" Saving {self.settings_ini}" )

        self.setvalue( "dot", "cols",           self.dot.cols,           "Number of dot columns" )
        self.setvalue( "dot", "rows",           self.dot.rows,           "Number of dot rows" )
        self.setvalue( "dot", "size",           self.dot.size,           "Size of each dot (in pixels)" )
        self.setvalue( "dot", "threshold",      self.dot.threshold,      "Default luminance threshold used to detect dots (16-255)" )
        self.setvalue( "dot", "xscale",         self.dot.xscale,         "Default horizontal scale factor to use to scale photo res to input display (0.0=auto)" )
        self.setvalue( "dot", "yscale",         self.dot.yscale,         "Default vertical scale factor to use to scale photo res to input display (0.0=auto)" )
        self.setvalue( "dot", "threshold_used", self.dot.threshold_used, "Actual luminance threshold that was used" )
        self.setvalue( "dot", "xscale_used",    self.dot.xscale_used,    "Actual horizontal scale factor that was used" )
        self.setvalue( "dot", "yscale_used",    self.dot.yscale_used,    "Actual vertical scale factor that was used" )

        self.setvalue( "clocks", "clktx", self.clocks.clktx, "clkTx frequency (in Hz)" )
        self.setvalue( "clocks", "clkrx", self.clocks.clkrx, "clkRx frequency (in Hz)" )

        self.setvalue( "input display", "width",       self.input.width,       "Input Display Width" )
        self.setvalue( "input display", "height",      self.input.height,      "Input Display Height" )
        self.setvalue( "input display", "htotal",      self.input.htotal,      "Input Display Horizontal Total" )
        self.setvalue( "input display", "vtotal",      self.input.vtotal,      "Input Display Vertical Total" )
        self.setvalue( "input display", "hfrontporch", self.input.hfrontporch, "Input Display Horizontal Front Porch" )
        self.setvalue( "input display", "vbackporch",  self.input.vbackporch,  "Input Display Verical Back Porch" )
        self.setvalue( "input display", "vsyncwidth",  self.input.vsyncwidth,  "Input Display Vertical Sync Width" )

        self.setvalue( "input display region", "xstart", self.idr.xstart, "Input Display Region X Start Position" )
        self.setvalue( "input display region", "ystart", self.idr.ystart, "Input Display Region Y Start Position" )
        self.setvalue( "input display region", "width",  self.idr.width,  "Input Display Region Width" )
        self.setvalue( "input display region", "height", self.idr.height, "Input Display Region Height" )

        self.setvalue( "output display", "width",      self.output.width,      "Output Display Width" )
        self.setvalue( "output display", "height",     self.output.height,     "Output Display Height" )
        self.setvalue( "output display", "htotal",     self.output.htotal,     "Output Display Horizontal Total" )
        self.setvalue( "output display", "hbackporch", self.output.hbackporch, "Output Display Horizontal Back Porch" )
        self.setvalue( "output display", "vbackporch", self.output.vbackporch, "Output Display Vertical Back Porch" )
        self.setvalue( "output display", "hsyncwidth", self.output.hsyncwidth, "Output Display Horizontal Sync Width" )
        self.setvalue( "output display", "vsyncwidth", self.output.vsyncwidth, "Output Display Vertical Sync Width" )

        self.setvalue( "output display region", "xstart", self.odr.xstart, "Output Display Region X Start Position" )
        self.setvalue( "output display region", "ystart", self.odr.ystart, "Output Display Region Y Start Position" )
        self.setvalue( "output display region", "width",  self.odr.width,  "Output Display Region Width" )
        self.setvalue( "output display region", "height", self.odr.height, "Output Display Region Height" )

        self.setvalue( "non-ar", "region0xstart", self.nonar.region0xstart, "Non-AR Region 0 X Start Position" )
        self.setvalue( "non-ar", "region0ystart", self.nonar.region0ystart, "Non-AR Region 0 Y Start Position" )
        self.setvalue( "non-ar", "region0width",  self.nonar.region0width,  "Non-AR Region 0 Width" )
        self.setvalue( "non-ar", "region0height", self.nonar.region0height, "Non-AR Region 0 Height" )
        self.setvalue( "non-ar", "region1xstart", self.nonar.region1xstart, "Non-AR Region 1 X Start Position" )
        self.setvalue( "non-ar", "region1ystart", self.nonar.region1ystart, "Non-AR Region 1 Y Start Position" )
        self.setvalue( "non-ar", "region1width",  self.nonar.region1width,  "Non-AR Region 1 Width" )
        self.setvalue( "non-ar", "region1height", self.nonar.region1height, "Non-AR Region 1 Height" )

        self.setvalue( "polynomial coefficients", "buffer", self.coeff.buffer, "Polynomial Coefficient Buffer Select" )

        self.setvalue( "global transform", "a11", self.gt.a11, "Global Transform A11 Coefficient" )
        self.setvalue( "global transform", "a12", self.gt.a12, "Global Transform A12 Coefficient" )
        self.setvalue( "global transform", "a13", self.gt.a13, "Global Transform A13 Coefficient" )
        self.setvalue( "global transform", "a21", self.gt.a21, "Global Transform A21 Coefficient" )
        self.setvalue( "global transform", "a22", self.gt.a22, "Global Transform A22 Coefficient" )
        self.setvalue( "global transform", "a23", self.gt.a23, "Global Transform A23 Coefficient" )

        self.setvalue( "local transform", "a11", self.lt.a11, "Local Transform A11 Coefficient" )
        self.setvalue( "local transform", "a12", self.lt.a12, "Local Transform A12 Coefficient" )
        self.setvalue( "local transform", "a13", self.lt.a13, "Local Transform A13 Coefficient" )
        self.setvalue( "local transform", "a21", self.lt.a21, "Local Transform A21 Coefficient" )
        self.setvalue( "local transform", "a22", self.lt.a22, "Local Transform A22 Coefficient" )
        self.setvalue( "local transform", "a23", self.lt.a23, "Local Transform A23 Coefficient" )

        self.setvalue( "warp", "pixelinterpolation", self.warp.pixelinterpolation, "Warp Engine Interpolation Type (1=Bilinear, 2=Sinc, 3=Lanczos)" )
        self.setvalue( "warp", "invalidr",           self.warp.invalidr,           "Warp Engine Invalid Color (Red)" )
        self.setvalue( "warp", "invalidg",           self.warp.invalidg,           "Warp Engine Invalid Color (Green)" )
        self.setvalue( "warp", "invalidb",           self.warp.invalidb,           "Warp Engine Invalid Color (Blue)" )

        if self.sconfig.has_section("manual transforms"):
            self.sconfig.remove_section( "manual transforms" )
        if len(self.transform_order) > 0:
            self.sconfig.add_section( "manual transforms" )
            for i,t in enumerate(self.transform_order):
                self.setvalue( "manual transforms", t.name, self.transform_value[i], transform_name[t.value] )

        with open(self.settings_ini,"w") as config_file:
            self.sconfig.write( config_file )




    def getint( self, section:str, key:str ):
        try:
            value = self.sconfig[section].getint(key)
            if value == None:
                raise Exception()
            return value
        except:
            exit( f"ERROR: {self.settings_ini} requires {key}= line inside [{section}] section!" )




    def getfloat( self, section:str, key:str ):
        try:
            value = self.sconfig[section].getfloat(key)
            if value == None:
                raise Exception()
            return value
        except:
            exit( f"ERROR: {self.settings_ini} requires {key}= line inside [{section}] section!" )




    def setvalue( self, section:str, key:str, value, comment:str ):
        str_value = str(value)
        num_spaces = 35 - len(key) - len(" = ") - len(str_value)
        self.sconfig[section][key] = str_value + (" "*num_spaces) + "; " + comment




    class Dot:
        cols:int
        rows:int
        size:int
        threshold:int
        xscale:float
        yscale:float
        threshold_used:int = 0
        xscale_used:float = 0.0
        yscale_used:float = 0.0

    class Clocks:
        clktx:int
        clkrx:int

    class Input:
        width:int
        height:int
        htotal:int
        vtotal:int
        hfrontporch:int
        vbackporch:int
        vsyncwidth:int

    class IDR:
        xstart:int
        ystart:int
        width:int
        height:int

    class Output:
        width:int
        height:int
        htotal:int
        hbackporch:int
        vbackporch:int
        hsyncwidth:int
        vsyncwidth:int

    class ODR:
        xstart:int
        ystart:int
        width:int
        height:int

    class NonAR:
        region0xstart:int
        region0ystart:int
        region0width:int
        region0height:int
        region1xstart:int
        region1ystart:int
        region1width:int
        region1height:int

    class PolynomialCoefficients:
        buffer:int

    class GlobalTransform:
        a11:float
        a12:float
        a13:float
        a21:float
        a22:float
        a23:float

    class LocalTransform:
        a11:float
        a12:float
        a13:float
        a21:float
        a22:float
        a23:float

    class Warp:
        pixelinterpolation:int
        invalidr:int
        invalidg:int
        invalidb:int



