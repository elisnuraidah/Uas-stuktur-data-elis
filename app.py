import streamlit as st
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

st.title("Deteksi Gejala COVID-19")
st.write("Aplikasi diagnosa COVID-19 menggunakan algoritma Decision Tree")

# Dataset
data = {
    'Demam': [1,1,0,1,1,0,1,0,0,1],
    'Batuk': [1,1,1,0,1,0,1,1,0,0],
    'SesakNapas': [1,0,0,0,1,0,0,1,1,1],
    'KehilanganPenciuman': [1,1,0,0,0,0,1,0,0,1],
    'KontakErat': [1,1,0,0,1,0,0,1,1,1],
    'Hasil': [1,1,0,0,1,0,1,1,0,1]
}

df = pd.DataFrame(data)
X = df.drop('Hasil', axis=1)
y = df['Hasil']

model = DecisionTreeClassifier()
model.fit(X, y)

st.subheader("Masukkan Gejala Pasien")

demam = st.selectbox("Demam", ["Tidak", "Ya"])
batuk = st.selectbox("Batuk", ["Tidak", "Ya"])
sesak = st.selectbox("Sesak Napas", ["Tidak", "Ya"])
penciuman = st.selectbox("Kehilangan Penciuman", ["Tidak", "Ya"])
kontak = st.selectbox("Kontak Erat", ["Tidak", "Ya"])

def konversi(x):
    return 1 if x == "Ya" else 0

if st.button("Proses Diagnosa"):
    data_input = [[
        konversi(demam),
        konversi(batuk),
        konversi(sesak),
        konversi(penciuman),
        konversi(kontak)
    ]]
    
    hasil = model.predict(data_input)

    if hasil[0] == 1:
        st.success("Hasil Diagnosa: POSITIF COVID-19")
    else:
        st.info("Hasil Diagnosa: NEGATIF COVID-19")
