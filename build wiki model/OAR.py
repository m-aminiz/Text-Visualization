# -*- coding: utf-8 -*-
import sys
import re
reload(sys)
#sys.setdefaultencoding('utf8')

__author__ = 'Mohammad'
from gensim.models import word2vec
import logging

aradic=['ه','ک','ک','و','ی','ی']

wordlist = ['ئ','‌','ا','آ','ب','پ','ت','ث','ج','چ','خ','ح','د','ذ','ر','ز','ژ','س','ش','ص','ض','ط','ظ','ع','غ','ف','ق','ک','گ','ل','م','ن','و','ه','ی']

arblist=['هٔ','ك','ک','ؤ','ي','ى']

letters = set(u'کك')

regex = re.compile(ur'[^\u0600-\u06FF]')

with open("F:\\wikitest.xml") as f:
#with open("testing.txt") as f:
    temp=f.readlines()
    flag=True
    for item in temp:
        for ch in item:
            if any(ch in s for s in wordlist):
                    if re.match(regex,ch):
                        print ch
                        with open("oar1.txt", 'a') as file:
                            file.write(ch)
                            flag = False
            else:
                if any(ch in s for s in arblist):
                    with open("oar1.txt", 'a') as file:
                        if ch is u'ك':
                            print ch
                            file.write('ک')
                            flag = False

                    #print aradic['ك']
                    #print ch
                    #print aradic.keys()

                else:
                    if not flag:
                        with open("oar1.txt", 'a') as file:
                            file.write(" ")
                            flag=True