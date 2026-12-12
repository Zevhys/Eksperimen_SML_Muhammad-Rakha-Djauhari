import importlib.util
from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "preprocessing" / "automate_Muhammad-Rakha-Djauhari.py"
RAW = ROOT / "telco_churn_raw" / "Telco-Customer-Churn.csv"
NOTEBOOK_OUT = ROOT / "preprocessing" / "telco_churn_preprocessing"


@pytest.fixture(scope="module")
def automate():
    assert SCRIPT.exists(), f"{SCRIPT.name} belum dibuat"
    spec = importlib.util.spec_from_file_location("automate", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_outputs_exist(automate, tmp_path):
    train, test = automate.preprocess(str(RAW), str(tmp_path))
    assert train.exists() and test.exists()


def test_no_missing_values(automate, tmp_path):
    train, test = automate.preprocess(str(RAW), str(tmp_path))
    assert not pd.read_csv(train).isna().any().any()
    assert not pd.read_csv(test).isna().any().any()


def test_same_columns_train_test_and_target_last(automate, tmp_path):
    train, test = automate.preprocess(str(RAW), str(tmp_path))
    train_df, test_df = pd.read_csv(train), pd.read_csv(test)
    assert list(train_df.columns) == list(test_df.columns)
    assert train_df.columns[-1] == "target"
    assert set(train_df["target"].unique()) == {0, 1}


def test_matches_notebook_output(automate, tmp_path):
    train, test = automate.preprocess(str(RAW), str(tmp_path))
    pd.testing.assert_frame_equal(pd.read_csv(train), pd.read_csv(NOTEBOOK_OUT / "train.csv"))
    pd.testing.assert_frame_equal(pd.read_csv(test), pd.read_csv(NOTEBOOK_OUT / "test.csv"))


def test_main_cli_writes_both_files(automate, tmp_path):
    automate.main(["--raw", str(RAW), "--out", str(tmp_path)])
    assert (tmp_path / "train.csv").exists() and (tmp_path / "test.csv").exists()
