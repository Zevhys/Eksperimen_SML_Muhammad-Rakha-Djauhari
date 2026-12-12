# Eksperimen_SML_Muhammad-Rakha-Djauhari

Eksperimen dan preprocessing otomatis dataset **Telco Customer Churn** (klasifikasi biner `Churn`).

```
telco_churn_raw/                         data mentah (Telco-Customer-Churn.csv)
preprocessing/
├── Eksperimen_Muhammad-Rakha-Djauhari.ipynb   load data, EDA, preprocessing
├── automate_Muhammad-Rakha-Djauhari.py        preprocessing otomatis (hasil konversi notebook)
└── telco_churn_preprocessing/                 train.csv dan test.csv siap latih
tests/                                   pytest: output script harus identik dengan hasil notebook
.github/workflows/preprocess.yml         GitHub Actions: jalankan preprocessing saat data atau skrip berubah
```

Jalankan manual:

```bash
pip install -r requirements.txt
python preprocessing/automate_Muhammad-Rakha-Djauhari.py \
  --raw telco_churn_raw/Telco-Customer-Churn.csv \
  --out preprocessing/telco_churn_preprocessing
```

Folder `.workflow/` hanya berisi catatan. Berkas workflow aktif ada di `.github/workflows/` karena itulah satu-satunya lokasi yang dibaca GitHub Actions.
