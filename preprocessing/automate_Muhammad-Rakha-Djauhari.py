"""Preprocessing otomatis dataset Telco Customer Churn.

Langkah-langkahnya sama dengan notebook `Eksperimen_Muhammad-Rakha-Djauhari.ipynb`
(bagian 3), hanya distrukturkan sebagai fungsi agar bisa dijalankan otomatis.

Contoh:
    python preprocessing/automate_Muhammad-Rakha-Djauhari.py \
        --raw telco_churn_raw/Telco-Customer-Churn.csv \
        --out preprocessing/telco_churn_preprocessing
"""
import argparse
from pathlib import Path

import pandas as pd
from sklearn.model_selection import train_test_split

RANDOM_STATE = 42
TEST_SIZE = 0.2
BINARY_MAP = {"No": 0, "Yes": 1, "Female": 0, "Male": 1}


def _is_text(series: pd.Series) -> bool:
    return not pd.api.types.is_numeric_dtype(series)


def preprocess(raw_path: str, out_dir: str) -> tuple[Path, Path]:
    """Baca data mentah, proses, lalu tulis train.csv dan test.csv ke `out_dir`."""
    df = pd.read_csv(raw_path)

    # 1. Buang customerID
    data = df.drop(columns="customerID")

    # 2. TotalCharges ke numerik; kosong (hanya pada tenure = 0) diisi 0
    data["TotalCharges"] = pd.to_numeric(data["TotalCharges"].str.strip().replace("", pd.NA), errors="raise")
    if not (data.loc[data["TotalCharges"].isna(), "tenure"] == 0).all():
        raise ValueError("TotalCharges kosong ditemukan pada pelanggan dengan tenure > 0")
    data["TotalCharges"] = data["TotalCharges"].fillna(0.0)

    # 3. Hapus baris duplikat
    data = data.drop_duplicates().reset_index(drop=True)

    # 4. Encode target
    target = (data["Churn"] == "Yes").astype(int).rename("target")
    features = data.drop(columns="Churn")

    # 5. Encode kolom biner
    binary_cols = [
        c for c in features.columns
        if _is_text(features[c]) and set(features[c].unique()) <= set(BINARY_MAP) and features[c].nunique() == 2
    ]
    for col in binary_cols:
        features[col] = features[col].map(BINARY_MAP).astype(int)

    # 6. One-hot kolom kategorikal lainnya
    categorical_cols = [c for c in features.columns if _is_text(features[c])]
    features = pd.get_dummies(features, columns=categorical_cols, drop_first=True, dtype=int)

    # 7. Split stratified 80:20
    X_train, X_test, y_train, y_test = train_test_split(
        features, target, test_size=TEST_SIZE, random_state=RANDOM_STATE, stratify=target
    )
    train_df = X_train.assign(target=y_train)
    test_df = X_test.assign(target=y_test)

    # 8. Simpan
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    train_path, test_path = out / "train.csv", out / "test.csv"
    train_df.to_csv(train_path, index=False)
    test_df.to_csv(test_path, index=False)
    return train_path, test_path


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Preprocessing otomatis Telco Customer Churn")
    parser.add_argument("--raw", required=True, help="Path CSV data mentah")
    parser.add_argument("--out", required=True, help="Folder keluaran train.csv dan test.csv")
    args = parser.parse_args(argv)
    train_path, test_path = preprocess(args.raw, args.out)
    print(f"Tersimpan: {train_path} , {test_path}")


if __name__ == "__main__":
    main()
