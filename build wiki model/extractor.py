# -*- coding: utf-8 -*-

__author__ = 'Mohammad'
import re
from hazm import *

first = re.compile(r'      <text xml:space="preserve">(.*?)',re.S|re.M)
end = re.compile(r'(.*?)</text>',re.S|re.M)
flag = False
count = 1
with open("fawiki-20181220-pages-articles-multistream.xml") as f:
        for item in f:
            item = item.decode('utf-8')
            match = first.match(item)
            if match:
                flag = True
            matchend = end.match(item)
            if matchend:
                flag = False
            if flag:
                with open('extracted.txt','a') as h:
                    h.write(item.encode('utf-8'))
                    print count
            count +=1
