import tensorflow as tf
from tensorflow.keras.models import load_model
from fastapi import FastAPI
import numpy as np
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import pickle
import uvicorn
import string
from pydantic import BaseModel
from tensorflow.keras.preprocessing.sequence import pad_sequences
app=FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
def predicttext(tokenizer,max_len,text,model,temperature=0.7):
  text=text.lower()
  text=text.translate(str.maketrans("","",string.punctuation))
  s=tokenizer.texts_to_sequences([text])[0]
  s=pad_sequences(
      [s],maxlen=max_len,padding="pre"
  )
  p=model.predict(s,verbose=0)[0]
  p = np.asarray(p).astype("float64")
  p = np.log(p + 1e-10) / temperature
  exp_p = np.exp(p)
  p = exp_p / np.sum(exp_p)
  next_index = np.random.choice(len(p), p=p)
  return   tokenizer.index_word.get(
        next_index,
        "<unknown>"
    )
class Input(BaseModel):
    data:str
@app.post("/predict")
def predict_word(data:Input):
    model=load_model("TrainModel.keras")
    with open("tokenizer.pkl", "rb") as f:
     tokenizer = pickle.load(f)
    with open("maxlen.pkl","rb") as f:
     max_len=pickle.load(f)
    return {"text":predicttext(tokenizer,max_len,data.data,model)}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)