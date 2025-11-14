from myABBR import *

# シンプルクォート
def sqHDL(xx):
    '''sqHDL(xx)=ql.QuoteHandle(ql.SimpleQuote(xx))'''
    return ql.QuoteHandle(ql.SimpleQuote(xx))