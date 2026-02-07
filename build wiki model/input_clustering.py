from gensim.models import word2vec
from gensim.test.utils import datapath
from gensim.models.word2vec import Text8Corpus
from gensim.models.phrases import Phrases, Phraser


bigram_reloaded = Phraser.load("my_bigram_model.pkl")
sentences = word2vec.Text8Corpus('input_text.txt')
new_sentences = bigram_reloaded[sentences]
