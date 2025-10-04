class SimpleTokenizer:
    
    def __init__(self,vocab):
        self.vocab = vocab
        # print(f"Vocab items: {self.vocab.items()}")
        self.indexed_vocab = {idx: word for word, idx in vocab.items()}
        self.inv_vocab = {word: index for word, index in vocab.items()}
        self.unk_token = '[UNK]'
        self.inv_vocab[self.unk_token] = 99999

    def tokenize(self, text):
        words = text.split()
        return [self.resolve_into_token(word.lower()) for word in words]

    def resolve_into_token(self, word):
        if self.vocab.has_word(word):
            return self.inv_vocab[word]
        else:
            return self.inv_vocab[self.unk_token]
        
    
    def detokenize(self, tokens):
        return ' '.join([self.indexed_vocab.get(token, self.unk_token) for token in tokens])