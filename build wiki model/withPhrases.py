# -*- coding: utf-8 -*-

__author__ = 'Mohammad'
from gensim.models import word2vec
from gensim.test.utils import datapath
from gensim.models.word2vec import Text8Corpus
from gensim.models.phrases import Phrases, Phraser
import logging


#corpus_root = 'D:\wiki.txt'
#newcorpus = PlaintextCorpusReader(corpus_root, '.*')v
#main.train(newcorpus)
#sentences = word2ve` c.Text8Corpus('D:\enwiki-latest-pages-articles1.xml-p000000010p000030302')

#Logging
logging.basicConfig(format='%(asctime)s : %(levelname)s : %(message)s', level=logging.INFO)

sentences = word2vec.Text8Corpus('final_process.txt')
phrases = Phrases(sentences, min_count=5, threshold=1)
a = phrases[['آلفرد', 'هیچکاک', 'نور','سفید','برفی','شدت','پیشرفت']]
bigram = Phraser(phrases)
bigram.save("bigram.pkl")

for i in a:
    print(i)
#Create Model & Save
'''
sentences = word2vec.Text8Corpus('oard.txt')
model = word2vec.Word2Vec(sentences)
#model.save('FarsiPart01')
#more_sentences = word2vec.Text8Corpus('F:\wiki02.xml')
#model.train(more_sentences)
#more_sentences = word2vec.Text8Corpus('F:\wiki03.xml')
#model.train(more_sentences)
model.save_word2vec_format('FinalModel')
'''
'''
#Resuming training
model= word2vec.Word2Vec.load('FarsiCompleted')
more_sentences = word2vec.Text8Corpus('D:\wiki01.txt')
model.train(more_sentences)
more_sentences = word2vec.Text8Corpus('D:\wiki01.txt')
model.train(more_sentences)
model.save('Farsi')
'''

# Load Model And Fetch

#model= word2vec.Word2Vec.load('FarsiCompleted')
# model= word2vec.Word2Vec.load_word2vec_format('FinalModel')
# model=model.most_similar(positive=[u'امریکا',u'روحانی'],negative=[u'ایران'])
# for item in model:
#     print item[0]
'''
with open("manual.txt", 'w') as file:
            file.writelines( list( "%s\n" % item[0].encode('utf-8') for item in model ) )
'''


'''
for item in model:
    print item[0].encode('utf-8')
'''
