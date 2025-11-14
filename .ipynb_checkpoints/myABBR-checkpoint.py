#---- A. ライブラリインポート ----
import QuantLib as ql; import datetime as dt; import numpy as np; import pandas as pd
import matplotlib.pyplot as plt; import matplotlib.ticker as mtick

#---- B. matplotlib初期設定 日本語フォントとサイズ、グラフサイズ ----
plt.rcParams.update({"font.family" :"Hiragino Sans",
                    "font.size"    :9,
                    "figure.figsize":[4.5,2.5]})

#---- C. numpy初期設定 ----
def nA(LIST):        return np.array(LIST)

#---- E. 日付関連メソッドの短縮系 ----
# Days, Months, Years -- pD()やadvance()で使用
DD = ql.Days;    WW = ql.Weeks
MM = ql.Months;  YY = ql.Years

def jDT(yyyy,mm,dd):    #Japan日付
    return ql.Date(dd,mm,yyyy)

def iDT(isoDT):         #iso日付
    return ql.Date(isoDT, '%Y-%m-%d')

def dDT(dtTIME):        #datetimeからQL Date
    return ql.Date().from_date(dtTIME)

def setEvDT(evDT):      #evaludationDate設定
    return ql.Date().from_date(dtTIME)

def pD(txt: str):
    return ql.Period(txt)

#---- F. 短縮形リスト ----
# Calendar
calJP = ql.Japan()
# DayCounter
dcA365 = ql.Actual365Fixed()
# T+ days (settle days)
Tp2 = 2
# compound
cmpdCMP = ql.Compounded
cmpdCNT = ql.Continuous
cmpdSPL = ql.Simple
# payment frequency
fredA   = ql.Annual
freqSA  = ql.Semiannual
freqQ   = ql.Quarterly
freqD   = ql.Daily
# tenor (period version for freq)
pdFreqA  = ql.Period(ql.Annual)
pdFreqSA = ql.Period(ql.Semiannual)
pdFreqQ  = ql.Period(ql.Quarterly)
pdFreqD  = ql.Period(ql.Daily)
