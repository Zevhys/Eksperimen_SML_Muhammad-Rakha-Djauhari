# .workflow

Folder ini hanya catatan. Workflow GitHub Actions yang aktif ada di
`.github/workflows/preprocess.yml`, karena GitHub hanya membaca workflow dari lokasi tersebut.

`preprocess.yml` dijalankan saat `push` mengubah data mentah, skrip `automate_*.py`, `requirements.txt`,
atau workflow itu sendiri, dan juga lewat tombol *Run workflow* (`workflow_dispatch`). Ia menjalankan tes,
memproses data, mengunggah artefak `telco_churn_preprocessing`, lalu meng-commit dataset terbaru ke repo.
Push dengan `GITHUB_TOKEN` tidak memicu run baru, sehingga tidak ada loop.
