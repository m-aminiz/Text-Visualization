# -*- coding: utf-8 -*-

import sys
reload(sys)
sys.setdefaultencoding('utf8')

__author__ = 'Mohammad'


import re
from hazm import *

def each_utf8_char(ustr, pointer=0):
  #ustr = ustr.encode('utf-8')
  slen = len(ustr)
  char = ustr[pointer] if slen > pointer else False
  while char:
    charVal = ord(char)
    if charVal < 128:
      bytes = 1
    elif charVal < 224:
      bytes = 2
    elif charVal < 240:
      bytes = 3
    elif charVal < 248:
      bytes = 4
    elif charVal == 252:
      bytes = 5
    else:
      bytes = 6
    yield ustr[pointer:pointer+bytes]
    pointer += bytes
    char = ustr[pointer] if slen > pointer else False

#old
'''
ardic=['ه','ه','ک','ک','و','ی','ی']

wordlist = ['أ','ئ','‌','ا','آ','ب','پ','ت','ث','ج','چ','خ','ح','د','ذ','ر','ز','ژ','س','ش','ص','ض','ط','ظ','ع','غ','ف','ق','ک','گ','ل','م','ن','و','ه','ی']

arblist=['ة','ه','ك','ک','ؤ','ي','ى']
'''

ardic=['ا','ه','ه','ک','ک','و','ی','ی']

wordlist = ['ئ','‌','ا','آ','ب','پ','ت','ث','ج','چ','خ','ح','د','ذ','ر','ز','ژ','س','ش','ص','ض','ط','ظ','ع','غ','ف','ق','ک','گ','ل','م','ن','و','ه','ی']

arblist=['أ','ة','ه','ك','ک','ؤ','ي','ى']

sign=['ً','ٌ','ٍ','َ','ُ','ِ','ّ','ْ','ٔ','ٕ','ٟ','ٓ']

#m = Normalizer()
count=1
with open("new.txt") as f:
#with open("testing.txt") as f:
    for item in f:

        flag=True
        item = item.decode('utf-8')
        #result = re.sub(ur'[^\u0600-\u06FF\uFB8A\u067E\u0686\u06AF\u0020\u000a\u200C\u007C]',u'',item)
        #result = re.sub(ur'[^\u0600-\u06FF\uFB8A\u067E\u0686\u06AF\u0020\u000A\u200C]',u' ',item)
        #result = m.normalize(result)
        print "Line: ",count
        for ch in each_utf8_char(item.encode('utf-8')):
            if any(ch in s for s in wordlist):
                with open("final_process.txt", 'a') as file:
                    file.write(ch)
                    flag = False
            else:
                if any(ch in s for s in arblist):
                    with open("final_process.txt", 'a') as file:
                        idx=arblist.index(ch)
                        file.write(ardic[idx])
                        flag = False

                    #print aradic['ك']
                    #print ch
                    #print aradic.keys()
                elif any(ch in s for s in sign):
                    with open("final_process.txt", 'a') as file:
                            file.write('')
                else:
                    if not flag:
                        with open("final_process.txt", 'a') as file:
                            file.write(" ")
                            flag=True
        count +=1








    '''
    #print temp
    soup = BeautifulSoup(temp,'xml')
    print(soup.prettify().encode('utf-8'))
    for link in soup.find_all('text'):
        print link



with open("F:\\wik.xml") as f:
    temp=f.readlines()
    x=''
    for item in temp:
        x+=item
    sp=x.split('</page>')
    for item in sp:
        start='<text xml:space="preserve">'
        end='</text>'
        m= item.find(start)
        n=item.find(end)
        content=x[m+start.__len__():n]
        with open("manual.txt", 'w') as file:
            file.writelines( content )
'''
