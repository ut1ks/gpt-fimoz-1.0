import os
from utils import read_classification_from_file
from confmat import BinaryConfusionMatrix


def quality_score(tp, tn, fp, fn):
    nahore = tp + tn
    dole = tp + tn + 10 * fp + fn
    if dole == 0:
        return 0.0
    return nahore / dole


def compute_quality_for_corpus(corpus_dir):
    truth_cesta = os.path.join(corpus_dir, '!truth.txt')
    pred_cesta = os.path.join(corpus_dir, '!prediction.txt')

    t = read_classification_from_file(truth_cesta)
    p = read_classification_from_file(pred_cesta)

    matice = BinaryConfusionMatrix(pos_tag='SPAM', neg_tag='OK')
    matice.compute_from_dicts(t, p)
    d = matice.as_dict()

    return quality_score(d['tp'], d['tn'], d['fp'], d['fn'])
