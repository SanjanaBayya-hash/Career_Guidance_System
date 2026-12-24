import re
try:
 from nltk.tokenize import TreebankWordTokenizer
 _tokenizer=TreebankWordTokenizer()
except Exception:_tokenizer=None
def preprocess(text):
 text=(text or '').lower();text=re.sub(r'[^a-z0-9+#.\s]',' ',text);text=re.sub(r'\s+',' ',text).strip()
 if not text:return ''
 if _tokenizer:return ' '.join(_tokenizer.tokenize(text))
 return text
