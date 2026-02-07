# -*- coding: utf-8 -*-

__author__ = 'Mohammad'
from gensim.models import word2vec
from gensim.test.utils import datapath
from gensim.models.word2vec import Text8Corpus
from gensim.models.phrases import Phrases, Phraser
import logging


bigram_reloaded = Phraser.load("bigram.pkl")
sentences = word2vec.Text8Corpus('final_process.txt')
new_sentences = bigram_reloaded[sentences]
model = word2vec.Word2Vec(new_sentences)
model.wv.save_word2vec_format('PH_WikipediaVecModel')

