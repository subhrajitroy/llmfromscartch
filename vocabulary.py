class Vocabulary:
    def __init__(self, vocab_file):
        self.words = set()
        self.load_vocab(vocab_file)
       

    def load_vocab(self, vocab_file):
        with open(vocab_file, 'r') as f:
            for line in f:
                sentence_words = line.split(' ')
                self.words.update([word.lower() for word in sentence_words if word.strip() != ''])

    def items(self):
        items = {word: idx for idx, word in enumerate(sorted(self.words))} 
        # print(items)
        return items.items()
    
    def has_word(self, word):
        return word in self.words
    