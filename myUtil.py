from myABBR import *

# シンプルクォート
def sqHDL(xx):
    '''sqHDL(xx)=ql.QuoteHandle(ql.SimpleQuote(xx))'''
    return ql.QuoteHandle(ql.SimpleQuote(xx))

# フラットフォワード ** OBJとTSHの２つを戻す点に注意 **
def ffTSH(settleDT, rate, dc=dcA365, cmpd=2, freq=1):
    '''ffTSH(settleDT, rate, dc=dcA365, cmpd=2, freq=1)
                                          = ffCrvOBJ, ql.YTS(ql.FlatForward(...))
       cmpd=2:Continuous 1:Compounded, freq=1:Annual 2:Semiannual'''
    ffCrvOBJ = ql.FlatForward(settleDTm, rate, dc, cmpd, freq)
    ffCrvOBJ.enableExtrapolation()
    return (ffCrvOBJ, ql.YieldTermStructureHandle(ffCrvOBJ))