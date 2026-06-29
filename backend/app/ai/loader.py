from transformers import BertTokenizer
from transformers import BertForSequenceClassification

import joblib

from .config import MODEL_PATH
from .config import LABEL_ENCODER_PATH

tokenizer = BertTokenizer.from_pretrained(MODEL_PATH)

model = BertForSequenceClassification.from_pretrained(MODEL_PATH)

label_encoder = joblib.load(LABEL_ENCODER_PATH)

model.eval()