from django.shortcuts import render
from django.conf import settings
from django.core.files.storage import FileSystemStorage
from gensim.models import word2vec
from gensim.test.utils import datapath
from gensim.models.word2vec import Text8Corpus
from gensim.models.phrases import Phrases, Phraser
import re
import regex
from hazm import *
import logging
import sys
from gensim.models.keyedvectors import KeyedVectors
import pandas as pd
from sklearn.cluster import KMeans
import json
import time
from sklearn.cluster import DBSCAN
from PersianStemmer import PersianStemmer

from form.settings import mymodel, bigram_reloaded


def simple_upload(request):
    open('media/generated_data/flare.json', 'w').close()
    open('media/generated_data/first_parse_output.txt', 'w').close()
    open('media/generated_data/final_output.txt', 'w').close()
    open('media/generated_data/deleted_stops_output.txt', 'w').close()
    # form = ContactForm(request.POST)
    # if form.is_valid():
    #     num = form.cleaned_data['number']
    if request.method == 'POST' and request.FILES['myfile']:
        tic = time.clock()
        num = request.POST.get('num')
        myfile = request.FILES['myfile']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        uploaded_file_url = fs.url(filename)
        wc = word_clustering(int(num),uploaded_file_url)
        toc = time.clock()
        print(toc - tic)
        return render(request, 'visual.html', {
            'uploaded_file': wc
        })
    return render(request, 'simple_upload.html')


def first_parse(url):
    m = Normalizer()
    ps = PersianStemmer()
    count=1
    with open(url,encoding='utf-8') as f:
    #with open("testing.txt") as f:
        for item in f:
            #Remove {}
            result = re.sub(r'{(.*?)}',' ',item)
            #Remove non UTF-8 chars
            #result = regex.sub(ur'[^\u0600-\u06FF\uFB8A\u0020\u000A\u200C\u007C\u003A\u0022\u0028\u0029\u007B\u007D\u05F4\u002E\u0028\u0029\u002D\u002F\u003D\u2215]',u'',item)
            result = regex.sub(r'[^\u0600-\u06FF\uFB8A\u0020\u000A\u200C\u007C\u003A\u0022\u0028\u0029\u05F4\u0028\u0029\u002D\u002F\u003D\u2215\u0332\u005F]',u'',result)
            #Remove Pronoun sign
            result = re.sub(r'[\u060C\u061B\u0621\u0654\u0332]',u' ',result)

            #Hazm Normalize
            result=m.normalize(result)
            result=m.affix_spacing(result)
            result=m.character_refinement(result)
            result=ps.run(result)
            with open('media/generated_data/first_parse_output.txt','ab') as f:
                f.write(result.encode('utf-8'))
            with open('media/generated_data/first_parse_output.txt', 'a',encoding='utf-8') as f:
                f.write(' ')
            count+=1

def get_my_key(obj):
  return obj['size']

def word_clustering(cluster_number,url):
    first_parse(url[1:])

    with open('media/generated_data/first_parse_output.txt', 'r',encoding='utf-8') as f:
        matn = f.read().split()
    with open('media/generated_data/persian_stop_words.txt', 'r',encoding='utf-8') as f:
        stop = f.read().splitlines()

    res = []
    res1 = []

    ps = PersianStemmer()
    for m in matn:
        res.append(ps.run(m))

    for m in matn:
        if m not in stop:
            res1.append(m)

    with open('media/generated_data/deleted_stops_output.txt', 'w',encoding='utf-8') as f:
        for r in res1:
            f.write("%s " % r)

    # bigram_reloaded = Phraser.load("media/models/bigram.pkl")
    sentences = word2vec.Text8Corpus('media/generated_data/deleted_stops_output.txt')
    new_sentences = bigram_reloaded[sentences]

    duplicate = []
    for r in new_sentences:
        for l in range(0,len(r)):
            duplicate.append(r[l])

    duplicate = list(dict.fromkeys(duplicate))
    with open('media/generated_data/final_output.txt', 'w',encoding='utf-8') as f:
        for d in duplicate:
            x = re.split("_", d)
            if len(x)==2 and x[0] == x[1]:
                f.write("%s " % x[0])
            else:
                f.write("%s " % d)
    model = mymodel

    with open('media/generated_data/final_output.txt', 'r', encoding='utf8') as f:
        text= f.read().split()
    res = []
    result = []
    word_dict = dict()
    txt = text[:-1]
    for c in range(0,len(text)):
        text[c] = ps.run(text[c])
    words = filter(lambda x: x in model.vocab, text)
    words = list(words)

    for t1 in words:
        for t2 in words:
            res.append(model.similarity(t1,t2))
        result.append(res)
        word_dict[t1] = res
        res = []


    kmeans = KMeans(n_clusters=cluster_number, random_state=0).fit(result)
    # kmeans = Kmeans.fit_predict(result)

    final_cluster = dict()
    counter = 0
    for w in words:
        final_cluster[w] = [kmeans.labels_[counter]]
        counter+=1

    for k1,v1 in final_cluster.items():
        c = 0
        val = 0
        for k2,v2 in final_cluster.items():
            if v1[0] == v2[0] and k1 != k2:
                val = val + word_dict[k1][c]
            c += 1
        v1.append(val)


    num_clusters = (list(set(kmeans.labels_)))
    child = []
    for i in range(0,len(num_clusters)):
        child.append({'name':i , 'children':[]})

    for k,v in final_cluster.items():
        for ch in child:
            if v[0] == ch['name']:
                ch['children'].append({'name':k , 'size':abs(v[1])})
                break

    main_output = {'name':'whole' , 'children':child}
    print(main_output)

    # for mo in main_output['children']:
    #     maxi = 0
    #     res = []
    #     for m in mo['children']:
    #         x = ps.run(m['name'])
    #         m['name'] = x
    #         if m['size'] >=  maxi :
    #             maxi = m['size']
    #             max_key = m['name']
    #     for m in mo['children']:
    #         if m['size']>= 0.6*maxi:
    #             res.append(m)
    #     mo['name'] = max_key
    #     mo['children'] = res

    for d in main_output['children']:
        dup = []
        lres = []
        for i in d['children']:
            x = ps.run(i['name'])
            i['name'] = x
            if x not in dup and x not in stop:
                dup.append(x)
                lres.append(i)

        lres.sort(reverse=True,key=get_my_key)
        key = lres[0]['name']
        x = ps.run(key)
        d['name'] = x
        if len(lres)>10:
            lres = lres[:10]
        d['children'] = lres


    f = open('media/generated_data/flare.json','w', encoding='utf8')
    f.write(json.dumps(main_output,ensure_ascii=False))
    f.close()

    return main_output


