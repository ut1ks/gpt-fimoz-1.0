from parser import parse_mail
from collections import Counter
from utils import read_classification_from_file
import os

class MyFilter:
    def __init__(self):
        self.is_trained = False
        self.spam_words = Counter()
        self.ok_words = Counter()
        self.total_spam_words = 0
        self.total_ok_words = 0
        self.vocab_size = 0

    def train(self, train_dir):
        truth_path = os.path.join(train_dir, "!truth.txt")
        truth = read_classification_from_file(truth_path)

        for fname, label in truth.items():
            mail_path = os.path.join(train_dir, fname)
            if not os.path.isfile(mail_path):
                continue

            tokens = parse_mail(mail_path)
            if label == "SPAM":
                self.spam_words.update(tokens)
                self.total_spam_words += len(tokens)
            elif label == "OK":
                self.ok_words.update(tokens)
                self.total_ok_words += len(tokens)

        self.vocab_size = len(self.spam_words.keys() | self.ok_words.keys())
        self.is_trained = True
    def test(self, test_dir):
        pred_path = os.path.join(test_dir, "!prediction.txt")
        with open(pred_path, "w", encoding="utf-8") as f:
            for fname in os.listdir(test_dir):
                if fname.startwith("!"):
                    continue
                # if something went wrong with train
                mail_path = os.path.join(test_dir, fname)
                tokens = parse_mail(mail_path)
                if not self.is_trained:
                    state = 'OK'
                else:
                    # there will be bayer algoritm
                    state = 'OK'
                f.write(f"{fname} {state}\n")
