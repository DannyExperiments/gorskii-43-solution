"""Create the public preprint without any network access or external images.

Run python3 paper/manuscript.py [output.pdf]. Requires ReportLab and five
Noto fonts in NOTO_DIR. This single source file is sufficient to typeset
the note. Source links point to libraries and published research.
"""
from pathlib import Path
import os,sys
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor as C
from reportlab.graphics.barcode import qr
from reportlab.graphics import renderPDF
from reportlab.graphics.shapes import Drawing

urls={
    "187": "https://img.lib-fond.ru/%D0%A0%D0%93%D0%91/%D0%A4.79%20%D0%A1%D0%BE%D0%B1%D1%80%D0%B0%D0%BD%D0%B8%D0%B5%20%D1%80%D1%83%D0%BA%D0%BE%D0%BF%D0%B8%D1%81%D0%BD%D1%8B%D1%85%20%D0%BA%D0%BD%D0%B8%D0%B3%20%D0%BF%D1%80%D0%BE%D1%82.%20%D0%90.%20%D0%92.%20%D0%93%D0%BE%D1%80%D1%81%D0%BA%D0%BE%D0%B3%D0%BE/JPG/%D1%84.79%20%E2%84%9643/DSC_5042.JPG",
    "237": "https://img.lib-fond.ru/%D0%A0%D0%93%D0%91/%D0%A4.79%20%D0%A1%D0%BE%D0%B1%D1%80%D0%B0%D0%BD%D0%B8%D0%B5%20%D1%80%D1%83%D0%BA%D0%BE%D0%BF%D0%B8%D1%81%D0%BD%D1%8B%D1%85%20%D0%BA%D0%BD%D0%B8%D0%B3%20%D0%BF%D1%80%D0%BE%D1%82.%20%D0%90.%20%D0%92.%20%D0%93%D0%BE%D1%80%D1%81%D0%BA%D0%BE%D0%B3%D0%BE/JPG/%D1%84.79%20%E2%84%9643/DSC_5095.JPG",
    "238": "https://img.lib-fond.ru/%D0%A0%D0%93%D0%91/%D0%A4.79%20%D0%A1%D0%BE%D0%B1%D1%80%D0%B0%D0%BD%D0%B8%D0%B5%20%D1%80%D1%83%D0%BA%D0%BE%D0%BF%D0%B8%D1%81%D0%BD%D1%8B%D1%85%20%D0%BA%D0%BD%D0%B8%D0%B3%20%D0%BF%D1%80%D0%BE%D1%82.%20%D0%90.%20%D0%92.%20%D0%93%D0%BE%D1%80%D1%81%D0%BA%D0%BE%D0%B3%D0%BE/JPG/%D1%84.79%20%E2%84%9643/DSC_5096.JPG",
    "viewer": "https://lib-fond.ru/lib-rgb/79/f79-43/",
    "note": "https://github.com/dbourdeau/cyphersolver/pull/1423",
    "case": "https://cyphersolver.com/solve/3926.html",
    "entry": "https://archive.org/details/2024_20251114/page/n305/mode/1up",
    "register": "https://archive.org/details/2024_20251114/page/n391/mode/1up",
    "supr": "https://suprasliensis.obdurodon.org/pages/supr183r.html",
    "evje": "https://litopys.org.ua/smotrgram/image029.png",
    "7": "https://viewer.rsl.ru/ru/rsl01002424819?page=7",
    "31": "https://viewer.rsl.ru/ru/rsl01002424819?page=31",
    "92": "https://viewer.rsl.ru/ru/rsl01002424819?page=92",
    "97": "https://viewer.rsl.ru/ru/rsl01002424819?page=97",
    "100": "https://viewer.rsl.ru/ru/rsl01002424819?page=100",
    "107": "https://viewer.rsl.ru/ru/rsl01002424819?page=107",
    "115": "https://viewer.rsl.ru/ru/rsl01002424819?page=115",
    "711": "https://viewer.rsl.ru/ru/rsl01002424819?page=711",
    "148": "https://img.lib-fond.ru/%D0%A0%D0%93%D0%91/%D0%A4.79%20%D0%A1%D0%BE%D0%B1%D1%80%D0%B0%D0%BD%D0%B8%D0%B5%20%D1%80%D1%83%D0%BA%D0%BE%D0%BF%D0%B8%D1%81%D0%BD%D1%8B%D1%85%20%D0%BA%D0%BD%D0%B8%D0%B3%20%D0%BF%D1%80%D0%BE%D1%82.%20%D0%90.%20%D0%92.%20%D0%93%D0%BE%D1%80%D1%81%D0%BA%D0%BE%D0%B3%D0%BE/JPG/%D1%84.79%20%E2%84%9643/DSC_5000.JPG",
    "mosin": "https://archive.org/details/2001_20230423/page/149/mode/1up",
    "sper": "https://archive.org/details/1929_20241229/page/n124/mode/1up",
    "calendar": "https://days.pravoslavie.ru/ABC/",
    "156": "https://img.lib-fond.ru/%D0%A0%D0%93%D0%91/%D0%A4.79%20%D0%A1%D0%BE%D0%B1%D1%80%D0%B0%D0%BD%D0%B8%D0%B5%20%D1%80%D1%83%D0%BA%D0%BE%D0%BF%D0%B8%D1%81%D0%BD%D1%8B%D1%85%20%D0%BA%D0%BD%D0%B8%D0%B3%20%D0%BF%D1%80%D0%BE%D1%82.%20%D0%90.%20%D0%92.%20%D0%93%D0%BE%D1%80%D1%81%D0%BA%D0%BE%D0%B3%D0%BE/JPG/%D1%84.79%20%E2%84%9643/DSC_5008.JPG",
    "170": "https://img.lib-fond.ru/%D0%A0%D0%93%D0%91/%D0%A4.79%20%D0%A1%D0%BE%D0%B1%D1%80%D0%B0%D0%BD%D0%B8%D0%B5%20%D1%80%D1%83%D0%BA%D0%BE%D0%BF%D0%B8%D1%81%D0%BD%D1%8B%D1%85%20%D0%BA%D0%BD%D0%B8%D0%B3%20%D0%BF%D1%80%D0%BE%D1%82.%20%D0%90.%20%D0%92.%20%D0%93%D0%BE%D1%80%D1%81%D0%BA%D0%BE%D0%B3%D0%BE/JPG/%D1%84.79%20%E2%84%9643/DSC_5023.JPG",
    "173": "https://img.lib-fond.ru/%D0%A0%D0%93%D0%91/%D0%A4.79%20%D0%A1%D0%BE%D0%B1%D1%80%D0%B0%D0%BD%D0%B8%D0%B5%20%D1%80%D1%83%D0%BA%D0%BE%D0%BF%D0%B8%D1%81%D0%BD%D1%8B%D1%85%20%D0%BA%D0%BD%D0%B8%D0%B3%20%D0%BF%D1%80%D0%BE%D1%82.%20%D0%90.%20%D0%92.%20%D0%93%D0%BE%D1%80%D1%81%D0%BA%D0%BE%D0%B3%D0%BE/JPG/%D1%84.79%20%E2%84%9643/DSC_5026.JPG",
    "179": "https://img.lib-fond.ru/%D0%A0%D0%93%D0%91/%D0%A4.79%20%D0%A1%D0%BE%D0%B1%D1%80%D0%B0%D0%BD%D0%B8%D0%B5%20%D1%80%D1%83%D0%BA%D0%BE%D0%BF%D0%B8%D1%81%D0%BD%D1%8B%D1%85%20%D0%BA%D0%BD%D0%B8%D0%B3%20%D0%BF%D1%80%D0%BE%D1%82.%20%D0%90.%20%D0%92.%20%D0%93%D0%BE%D1%80%D1%81%D0%BA%D0%BE%D0%B3%D0%BE/JPG/%D1%84.79%20%E2%84%9643/DSC_5033.JPG",
    "188": "https://img.lib-fond.ru/%D0%A0%D0%93%D0%91/%D0%A4.79%20%D0%A1%D0%BE%D0%B1%D1%80%D0%B0%D0%BD%D0%B8%D0%B5%20%D1%80%D1%83%D0%BA%D0%BE%D0%BF%D0%B8%D1%81%D0%BD%D1%8B%D1%85%20%D0%BA%D0%BD%D0%B8%D0%B3%20%D0%BF%D1%80%D0%BE%D1%82.%20%D0%90.%20%D0%92.%20%D0%93%D0%BE%D1%80%D1%81%D0%BA%D0%BE%D0%B3%D0%BE/JPG/%D1%84.79%20%E2%84%9643/DSC_5044.JPG",
    "193": "https://img.lib-fond.ru/%D0%A0%D0%93%D0%91/%D0%A4.79%20%D0%A1%D0%BE%D0%B1%D1%80%D0%B0%D0%BD%D0%B8%D0%B5%20%D1%80%D1%83%D0%BA%D0%BE%D0%BF%D0%B8%D1%81%D0%BD%D1%8B%D1%85%20%D0%BA%D0%BD%D0%B8%D0%B3%20%D0%BF%D1%80%D0%BE%D1%82.%20%D0%90.%20%D0%92.%20%D0%93%D0%BE%D1%80%D1%81%D0%BA%D0%BE%D0%B3%D0%BE/JPG/%D1%84.79%20%E2%84%9643/DSC_5049.JPG",
    "231": "https://img.lib-fond.ru/%D0%A0%D0%93%D0%91/%D0%A4.79%20%D0%A1%D0%BE%D0%B1%D1%80%D0%B0%D0%BD%D0%B8%D0%B5%20%D1%80%D1%83%D0%BA%D0%BE%D0%BF%D0%B8%D1%81%D0%BD%D1%8B%D1%85%20%D0%BA%D0%BD%D0%B8%D0%B3%20%D0%BF%D1%80%D0%BE%D1%82.%20%D0%90.%20%D0%92.%20%D0%93%D0%BE%D1%80%D1%81%D0%BA%D0%BE%D0%B3%D0%BE/JPG/%D1%84.79%20%E2%84%9643/DSC_5089.JPG",
    "parallel": "https://archive.org/details/2024_20251114/page/n306/mode/1up"
}
F=Path(os.environ.get('NOTO_DIR','/usr/share/fonts/truetype/noto'))
for n,t in [('r','Serif-Regular'),('b','Serif-Bold'),('s','Sans-Regular'),('h','Sans-Bold'),('i','Serif-Italic')]:
    pm.registerFont(TTFont(n,str(F/('Noto'+t+'.ttf'))))
W,H=630,840
M,R=47,583
A=R-M
# Reproducible publication date for this edition, at midnight UTC.
os.environ.setdefault("SOURCE_DATE_EPOCH", "1797033600")
ink='#192c2c'; dark='#133e3d'; red='#993420'; gold='#be8b40'; gray='#435954'; rule='#b7c5b9'; paper='#f9f7f0'; pale='#e6ede6'; white='#ffffff'
def rect(x,y,w,h,c):
    p.setFillColor(C(c));p.rect(x,H-y-h,w,h,stroke=0,fill=1)
def line(x,y,X,Y,c=rule,sw=.65):
    p.setStrokeColor(C(c));p.setLineWidth(sw);p.line(x,H-y,X,H-Y)
def txt(x,y,t,size=11,font='s',color=ink,align='l',maxw=0):
    missing=[l for l in t if ord(l) not in pm.getFont(font).face.charWidths]
    if missing:print('Missing',num,repr(missing),t)
    w=pm.stringWidth(t,font,size)
    if maxw and w>maxw+.1:print('Width',num,round(w-maxw,1),t)
    p.setFillColor(C(color));p.setFont(font,size)
    {'l':p.drawString,'r':p.drawRightString,'c':p.drawCentredString}[align](x,H-y,t)
def para(x,y,w,s,fs=11.25,lead=16.9,f='r',color=ink,limit=None):
    cur=''
    for token in s.split():
        u=(cur+' '+token).strip()
        if pm.stringWidth(u,f,fs)>w and cur:
            txt(x,y,cur,fs,f,color,maxw=w);cur=token;y+=lead
        else:cur=u
    if cur:txt(x,y,cur,fs,f,color,maxw=w)
    if limit and y>limit:print('Over',num,round(y-limit,1),cur)
    return y
def cap(x,y,w,s,limit=None):
    return para(x,y,w,s,9.1,12.6,'s',gray,limit)
def small(x,y,s,c=red):
    txt(x,y,s,9.15,'h',c)
def sub(x,y,s):
    txt(x,y,s,15,'b',dark)

output = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_suffix('.pdf')
p=Canvas(str(output),pagesize=(W,H),pageCompression=1,invariant=1)
p.setTitle('The Red Letters of Gorskii 43 - A Complete Solution to the Name Riddle of June 1654')
p.setAuthor('DannyExperiments')
p.setSubject('Иосиѳъ Заѡнѣга / Иосиф Заонега. Reading thirteen red letters in Russian State Library, Gorskii 79/43, folio 79v.')
p.setKeywords('Gorskii 43, Iosif Zaonega, calendar, Paschalia, Church Slavonic, historical cryptography, Butskikh XVII.29')
p.setCreator('DannyExperiments | Public research edition')
sand='#f1dfcc'; rust='#862e1d'; link='#12605a'; cream='#f9ecd4'; wheat='#efcc9d'
def urlbox(key,x,y,w,h):
    p.linkURL(urls[key],(x,H-y-h,x+w,H-y),thickness=0)
def ref(x,y,label,key,fs=9.3):
    z=pm.stringWidth(label,'h',fs)
    txt(x,y,label,fs,'h',link,maxw=R-x)
    line(x,y+2.7,x+z,y+2.7,link,.47)
    urlbox(key,x-1,y-fs-3,z+2,fs+8)
    return x+z
def refs(y,*items,x=M):
    for label,key in items:
        x=ref(x,y,label,key)+20
    if x>R+20:print('Links too wide',num,x-R-20)
def bookmark(n,title):
    global num
    num=n
    rect(0,0,W,H,paper)
    p.bookmarkPage('ch'+str(n))
    p.addOutlineEntry(title,'ch'+str(n))
def begin(n,kicker,title,deck):
    bookmark(n,title)
    small(M,41,'GORSKII 43     /     '+kicker.upper())
    txt(R,41,'RUSSIAN STATE LIBRARY     ·     79 / 43',9.15,'h',gray,'r')
    line(M,54,R,54)
    txt(M,98,title,26.5,'b',dark,maxw=A)
    para(M,127,A,deck,12.1,17.9,'s',gray,166)
def end():
    line(M,784,R,784)
    txt(M,807,'DannyExperiments     /     Research preprint 1.0.0     /     12 December 2026',9,'s',gray)
    txt(R,807,'%02d    /    07'%num,9.5,'h',dark,'r')
    p.showPage()
def center(x,y,t,size=12.5,style='b',color=ink,w=0):
    txt(x,y,t,size,style,color,'c',w)
def arrow(x,y,h=13):
    line(x,y,x,y+h,rust,1.05)
    line(x-3.6,y+h-4,x,y+h,rust,1.05)
    line(x+3.6,y+h-4,x,y+h,rust,1.05)
def qrcode(x,y,w,k):
    q=qr.QrCodeWidget(urls[k],barLevel='M',barBorder=4)
    a,b,c,d=q.getBounds()
    g=Drawing(w,w,transform=[w/(c-a),0,0,w/(d-b),0,0])
    g.add(q)
    rect(x,y,w,w,white)
    renderPDF.draw(g,p,x,H-y-w)
    urlbox(k,x,y,w,w)
def trow(y,labels,xs,widths,h=34,colors=None,fonts=None,bg=None,sz=10.7):
    if bg:rect(M,y,A,h,bg)
    for j,(label,x,width) in enumerate(zip(labels,xs,widths)):
        txt(x,y+h/2+sz*.34,label,sz,(fonts or ['s']*len(labels))[j],(colors or [ink]*len(labels))[j],maxw=width)
    line(M,y+h,R,y+h)
def body(y,s,limit=None,width=A,x=M):
    return para(x,y,width,s,11.45,17.1,'r',ink,limit)
def caption(y,s,limit=None,width=A,x=M):
    return para(x,y,width,s,9.8,14.3,'s',gray,limit)

bookmark(1,'The monk’s name')
rect(0,0,W,180,dark)
txt(M,40,'DANNYEXPERIMENTS    /    HISTORICAL CRYPTOGRAPHY',9.15,'h',wheat)
txt(R,40,'PREPRINT    1.0.0',9.15,'h',wheat,'r')
txt(M,99,'The Red Letters of Gorskii 43',32.7,'b',white,maxw=A)
txt(M,137,'A complete solution to the name riddle of June 1654',15.5,'s',cream,maxw=A)
body(216,'A monk asks his reader to find his name in red writing. Earlier in the same calendar, a lunar table runs out of numbers. Five pairs of red letters fill the space that remains. Three more sit on the upper border.',260)
small(M,295,'THE LAST BAND OF THE TABLE    /    FOLIO 79v')
txt(R,295,'EDITORIAL DIAGRAM',9.15,'h',gray,'r')
cw=A/7
for j,(u,l) in enumerate(zip(['КѲ','Л','И','С','Ѳ','З','Ѡ'],'ШКОИЪАН')):
    x=M+cw*j; mid=x+cw/2
    rect(x,313,cw,92,pale if j<2 else sand if j<5 else '#f4e9d8')
    center(mid,346,u,21,'b',ink if j<2 else rust)
    center(mid,390,l,21,'b',rust)
    if j<2:line(x,359,x+cw,359,rule)
    else:arrow(mid,351,15)
    if j:line(x,313,x,405,white if j not in (2,5) else paper,1 if j not in (2,5) else 4)
    center(mid,427,['29','30','ИО','СИ','ѲЪ','ЗА','ѠН'][j],11.5,'h',gray if j<2 else rust)
for start,stop,lab,co in [(0,2,'NUMBERED DAYS',gray),(2,5,'PERSONAL NAME',red),(5,7,'BYNAME BEGINS',red)]:
    line(M+cw*start+3,439,M+cw*stop-3,439,co,.85)
    center(M+cw*(start+stop)/2,456,lab,8.5,'h',co)
body(491,'Read down each pair from left to right. The first three spell ИОСИѲЪ. The next two give ЗАѠН. Continue along the three upright letters on the upper edge, ѢГА, to finish the byname.',534)
rect(M,555,A,104,dark)
center(W/2,601,'Иосиѳъ Заѡнѣга',27,'b',white)
center(W/2,634,'Иосиф Заонега     /     Iosif (Joseph) Zaonega',13.7,'s',wheat)
qrcode(R-82,684,82,'viewer')
small(M,697,'CHECK THE ORIGINAL')
caption(718,'Open the A. V. Gorskii collection, fond 79, no. 43. On opening 187, look at the left page. The QR code opens the library record. Underlined text links directly to the cited sources.',749,A-99)
refs(765,('Table, opening 187','187'),('Riddle, opening 237','237'),('Clues, opening 238','238'))
end()

begin(2,'The manuscript','Where the numbers stop','The writer gives the instructions at the end of the calendar. The place to use them is a rectangular table with room for thirty-five entries.')
sub(M,185,'The invitation')
body(210,'On folio 130r, the monk asks the reader to seek his name «во гранѣхъ … червлеными … начертанїи», roughly “in red writing at the edges or divisions.” The quotation omits intervening words. On 130v he gives separate grammatical clues for his personal name and his порекло, or byname.',269)
refs(292,('Year and invitation, ff. 129v-130r','237'),('Grammar, f. 130v','238'),('Printed transcription, XVII.29','parallel'))
sub(M,330,'Thirty numbered entries, five spare pairs')
caption(352,'Uppercase transcription of the five bands on f. 79v. Black numerals sit over red calendar keys. The last five positions have red writing on both levels. The numbers at left are modern labels.',369)
top=['А В Г Д Е Ѕ З','И Ѳ І АІ ВІ ГІ ДІ','ЕІ ЅІ ЗІ ИІ ѲІ К КА','КВ КГ КД КЕ КЅ КЗ КИ','КѲ Л И С Ѳ З Ѡ']
low=['Ѣ Ь О А Т Д Ц','Ѿ З Ъ Л Ю Р П','Б Ѳ Е Ч І И Ы','Н Ѧ С Г П Х Ѕ','Ш К О И Ъ А Н']
x0=M+74; cell=(A-74)/7
for b in range(5):
    y=389+b*45
    rect(M,y,74,44,dark)
    center(M+37,y+26,['1 - 7','8 - 14','15 - 21','22 - 28','29 - 30'][b],10.15,'h',cream)
    for j,(a,z) in enumerate(zip(top[b].split(),low[b].split())):
        x=x0+cell*j; keep=b==4 and j>=2
        rect(x+1,y,cell-1,44,sand if keep else pale if b%2==0 else '#eff1ea')
        center(x+cell/2,y+17,a,12.5,'b',rust if keep else ink)
        center(x+cell/2,y+36,z,12.5,'b',rust)
caption(634,'The caption specifies a thirty-day lunar reckoning. At day 23, Ѧ labels a disputed form by its position. The reading of the five spare pairs does not depend on that label.',653)
body(687,'A separate wheel on f. 66r supports the calendar interpretation. Of 1,680 alignments tested, the best predicts 28 of the 30 red keys. Days 16 and 26 differ. We used only the numbered part for this comparison.',730)
refs(762,('Day wheel, f. 66r','173'),('Lunar table, f. 79v','187'),('Easter table, f. 123v','231'))
end()

begin(3,'Reading order','Which way do the letters run?','A candidate reading should follow the thirty ordinary entries. We can test the order in the table before asking whether its letters spell a name.')
small(M,183,'REGULAR SCANS THAT SURVIVE EACH RULE')
for j,(n,lab) in enumerate([('64','Start with six choices, each with two possible answers.'),('8','Keep the black numerals in ascending order.'),('4','Keep each numeral beside its own red key in the reading.'),('1','Read each numeral immediately before its key.')]):
    y=197+j*34
    rect(M,y,55,32,dark if j==3 else pale)
    center(M+27.5,y+21,n,13.6,'b',white if j==3 else dark)
    txt(M+70,y+20.8,lab,11.25,'h' if j==3 else 's',dark,maxw=A-70)
    if j!=3:line(M+64,y+33,R,y+33)
caption(354,'The binary choices are band direction, column direction, starting level, pairs or rows, alternating within a band, and reversing across bands. The number-first rule is an assumption about how the table works. The count tests these 64 routes only.',387)
sub(M,425,'From the table to its border')
body(451,'The surviving route gives ИО СИ ѲЪ ЗА ѠН. The only yer (an ending sign), Ъ, suggests a word break after position six. The writer mentions red writing at the edges. The upper edge has three occupied, upright compartments. We infer the move there. The marks on the left edge require rotation and are partly damaged.',514)
line(M,535,R,535)
xs=[M+10,M+213,M+322]; ws=[197,100,202]
for j,z in enumerate([('Last band, columns 3-5','ИО СИ ѲЪ','Personal name'),('Last band, columns 6-7','ЗА ѠН','Start of byname'),('Upper edge, left to right','Ѣ Г А','End of byname')]):
    trow(535+j*32,z,xs,ws,32,[ink,rust,gray],['s','b','s'],pale if j==2 else None,10.6)
body(662,'In the source image, the final band begins at pixel (754, 1701) and the upper strip at (1408, 670). The image measures 4,288 by 2,848 pixels. Count from its top left. The accompanying coordinate table marks every sign.',706)
caption(728,'The case for reading the edge from left to right comes from the resulting word and from the historical evidence on the next page.',745)
refs(765,('Full image, DSC_5042.JPG','187'),('Manuscript catalogue','viewer'))
end()

begin(4,'The byname','Why keep the first two letters?','The shorter Онега is a historical byname too. Reading the whole sequence as Заонега accounts for both letters of the pair ЗА and fits the grammar clues.')
sub(M,184,'The ordinal clues on folio 130v')
body(209,'A small raised Л over по supports reading полгласная, “semivowel.” We take “third” as a position in that class. The reader can then count from one in the Moscow grammar of 1648. These historical classes overlap.',258)
xs=[M+11,M+217,M+373]; ws=[193,146,149]
for j,row in enumerate([('Printed class','Positions','Letters'),('Semivowels','3','З'),('Self-sounding vowels','1, 6, 7','А    Ѣ    Ѡ'),('Consonants','3, 11','Г    Н')]):
    trow(275+j*34,row,xs,ws,34,[cream]*3 if not j else [ink,ink,rust],['h']*3 if not j else ['s','s','b'],dark if not j else pale if j==2 else None,10.9)
body(440,'ЗАѠНѢГА contains all six letter types. А occurs twice, once under З and once on the edge. If we set aside the opening pair ЗА, the five remaining letters match the vowel and consonant lists exactly. A strict six-sign reading fails. The wording about a syllable allows more than one interpretation.',499)
refs(525,('Moscow vowels','92'),('Moscow consonants','97'),('Evje, 1619','evje'),('Clue on f. 130v','238'))
caption(549,'The 1619 edition inserts Ґ, so consonant 11 is М there. The calendar’s introduction parallels the Moscow preface, including an unusual gloss on Homer and the Chimera. That gives independent reason to prefer the Moscow ordering.',583)
refs(602,('Calendar preface, f. 41r','148'),('Moscow preface, image 7','7'))
sub(M,642,'The historical check')
body(668,'In his 2001 dictionary, A. G. Mosin cites Ивашко Спиридонов Заонега in 1641. A. V. Kuznetsov lists Ивашко Заонега at Totma in 1677-79. These records attest the byname. Reversing the upper edge gives Заѡнагѣ, which has the same letters but lacks that support. Neither record identifies our monk.',730)
refs(761,('Mosin, p. 149','mosin'))
txt(M+123,761,'Kuznetsov, Vologda 2020, pp. 101 and 211. Full titles on p. 7.',9.45,'s',gray,maxw=A-123)
end()

begin(5,'The personal name','Joseph and the final sign','The ink gives ИОСИѲЪ. The strongest objection is a word in the grammatical clue, тонко, meaning “thinly.” Under the printed rule, that points to Ь.')
small(M,179,'HOW TO CHECK THE READING ON THE SAME PAGE')
xs=[M+10,M+151,M+240]; ws=[134,84,284]
for j,row in enumerate([('Position','Reading','Compare on f. 79v'),('Above sign 6','Ѳ','The oval in 29 has the same inner stroke.'),('Below Ѳ','Ъ','The left stroke matches 10. Compare Ь at 2.'),('Below З','А','A faint crossbar distinguishes А from Л at 11.'),('Upper edge, first','Ѣ','Compare 1. The top touches the ruling.')]):
    trow(195+j*34,row,xs,ws,34,[cream]*3 if not j else [ink,rust,ink],['h']*3 if not j else ['s','b','s'],dark if not j else pale if j%2==0 else None,10.35)
caption(387,'These are typeset readings. Use the original to judge the strokes. In a comparison with 21 controls, all 26 image settings favored Ъ after Ѳ. Only 14 favored Ѣ on the edge. All ten settings that correctly classified every control favored both readings. They share one photograph.',421)
refs(447,('Compare the signs, f. 79v','187'),('Thin ending, 1648','107'),('Joseph in the same grammar','711'))
sub(M,490,'What the grammar can establish')
body(516,'The two consonants are С and Ѳ. One is a semivowel and the other is a “foreign” letter. Setting the pair ИО aside leaves С, И, Ѳ and Ъ in the order semivowel, vowel, foreign letter and attached sign. This reading assumes the clue describes a separate vowel. The phrase that joins the categories is ambiguous.',575)
body(608,'No rearrangement of the thirteen positions can produce Ь. We keep Ъ in the transcription. A much older manuscript, the Codex Suprasliensis, gives the same biblical Joseph with both endings on successive lines. It establishes spelling variation. The reason for this particular discrepancy remains unknown.',670)
rect(M,696,A,46,pale)
center(W/2,724,'Иосиѳъ   /   Иосиф   /   Iosif (Joseph)',15,'b',dark)
refs(764,('Codex Suprasliensis, 183r, lines 14-15','supr'),('Manuscript clue, f. 130v','238'))
end()

begin(6,'Testing alternatives','Cover three disputed letters','Hide the sign under Ѳ, the one under З and the first letter on the edge. Can we recover the two words without fixing the word break or the direction of the strip?')
rect(M,182,A,78,dark)
for j,s in enumerate(['ИО','СИ','Ѳ?','З?','ѠН','?ГА']):
    x=M+44+86.2*j
    center(x,220,s,20.7,'b',wheat if '?' in s else white)
    center(x,244,'PAIR '+str(j+1) if j!=5 else 'EDGE',8.15,'h',cream)
line(M+426,194,M+426,248,'#74928a')
body(291,'Try all 120 orders of the five pairs, each of 32 ways to turn them over, both directions of the three-letter edge, 11 places to insert it and 10 ways to split the result into two words of at least two positions. This gives 844,800 trials.',338)
caption(360,'For modern spellings, map ѣ, ѡ, ѳ, і and ё to е, о, ф, и and е. A question mark represents one letter. At the end of a word, a question mark or a final Ъ or Ь may also disappear.',383)
sub(M,419,'Which routes survive?')
xs=[M+10,M+242,M+394]; ws=[222,141,132]
for j,row in enumerate([('Vocabulary for second word','Pair order','Matches'),('3,064 dictionary headings','All tested','1'),('38,597 distinct words','All tested','4'),('38,597 distinct words','Table order','1')]):
    trow(439+j*31,row,xs,ws,31,[cream]*3 if not j else [ink,ink,rust],['h']*3 if not j else ['s','s','b'],dark if not j else pale if j==2 else None,10.8)
body(592,'The single match against the headings is Иосиф Заонега. All three extra matches with running text invert the last pair and insert the strip inside the table sequence. The last row keeps the physical order and tests 220 layouts. Restoring the three hidden letters also removes the alternatives.',654)
caption(687,'We used 938 calendar strings for the first word. A second program starts with words and fits the signs to them. It reproduces the results, even with a broader first list of 1,312 strings. The comparisons were designed after seeing the answer. They test these vocabularies and give no probability of correctness.',738)
refs(764,('Calendar index','calendar'),('Original table','187'))
txt(R,764,'Source reconstruction and both searches accompany this edition.',9.05,'s',gray,'r',315)
end()

begin(7,'Priority and sources','What the evidence establishes','The two names answer the question in the colophon. The date belongs to the text. The surviving copy could be later, and the monk’s biography remains unknown.')
sub(M,185,'June 1654')
body(210,'The year is 7162 from Creation. For June, subtract 5508 to get 1654. Division by 532, 15, 28 and 19 leaves 246, 7, 22 and 18, as in the text. The first cycle combines the last two. Andrew Beling had already established the date. A printed work from 1680 shares the binding.',269)
refs(295,('Opening 237','237'),('Beling, 7 December 2026','note'),('Catalogue no. 3926','case'))
sub(M,336,'The case for novelty')
body(362,'To our knowledge, this is the first reported solution of both names. In 2024 N. V. Butskikh listed XVII.29 as «не расшифрована» (undeciphered). Beling and the Cyphersolver catalogue still left both names open in December 2026. They draw on the same published source.',422)
body(452,'We found no earlier solution in the manuscript descriptions, the targeted checks of M. N. Speranskii’s 1929 book or the other publications examined. Unindexed print, other copies and unpublished readings limit this conclusion. The riddle is 372 years old. We cannot say how many readers solved it privately.',513)
refs(544,('Butskikh, entry XVII.29','entry'),('Solution register, p. 368','register'),('Speranskii, pp. 123-124','sper'))
small(M,581,'SELECTED REFERENCES')
caption(605,'N. V. Butskikh. Древнерусская криптография. 2024, pp. 314-315, 368. The neighboring entry XVII.30 concerns a different manuscript.',626)
caption(644,'A. G. Mosin. Уральский исторический ономастикон. 2001, p. 149. A. V. Kuznetsov. Народный именослов Русского Севера XV-XVII веков. Vologda, 2020, pp. 101, 211 and 389.',669)
rect(M,690,A,75,pale)
para(M+13,710,A-26,'DannyExperiments directed the research. OpenAI Codex deciphered the inscription and prepared this note, diagrams and code. Two other AI readers examined the specified folio and initially differed on the word break. This preprint has not undergone specialist peer review.',9.65,14,'s',dark,757)
end()
p.save()
