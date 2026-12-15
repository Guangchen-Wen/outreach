# Outreach

Which customers are likely to subscribe to a term deposit before the bank calls?
Outreach compares six classifiers on the same 9,043 holdout records. Change a
customer profile to update the prediction, or move the call threshold to see how
many subscribers a campaign would reach in the historical data.

## Run the demo

[Download the project](https://github.com/Guangchen-Wen/outreach/archive/refs/heads/main.zip)
and extract the whole folder. Install [uv](https://docs.astral.sh/uv/getting-started/installation/)
or Python 3.10 on the computer first. With uv, the launcher can fetch Python 3.10 for you.

| System | Start |
| --- | --- |
| Windows | Double-click `Start.bat`. |
| macOS | Double-click `Start.command`. If the ZIP lost its execute permission, run `sh Start.command` in the project folder. |
| Linux | Run `sh Start.command` in the project folder. |

The first start needs internet access to install dependencies. The data and
trained models are included. Keep the terminal open. If the browser does not
open, follow the local URL printed in the terminal. Press Ctrl+C to stop.

![Default customer, Random Forest, 44.5% predicted subscription probability](docs/prediction.png)

## Try it

1. Drag the call threshold from **50% to 40%**. The default customer moves to high priority while the probability stays at **44.5%**. Open **Campaign results** to see the change in recall.
2. Select **Pin prediction**, then the pencil next to the customer. Change a field and compare the new score with the original. Select **Done** to close the editor.
3. Open **Why this score?** for the main factors. **SHAP details** shows individual model inputs. These contributions describe the prediction, not the effect of changing a customer's circumstances.

**Models** compares the saved predictions independently of the live threshold.
**Feature impact** calculates SHAP values for a sample. **Records** loads an
individual holdout case. The SVM displays an uncalibrated score.

## Code and results

| File or folder | Purpose |
| --- | --- |
| `app.py`, `studio/` | Streamlit entry point and interactive interface |
| `src/prediction.py` | Profile validation, inference and holdout distributions |
| `src/data_preparation.py`, `src/eda.py` | Shared split, preprocessing and exploratory analysis |
| `src/model_tuning.py`, `src/models.py`, `src/shap_explanation.py` | Model selection, evaluation and explanations |
| `outputs/evaluation/model_summary.csv` | Saved results for six models and a majority-class baseline |
| `data/`, `models/`, `outputs/` | Raw and transformed data, fitted models and generated reports |

### Reproduce the analysis

Run these commands from the project root with uv. The test suite checks the
split, transformations, saved predictions and explanations.

```sh
uv run --python 3.10 --with-requirements requirements.txt python -m unittest discover -s tests
```

To retrain, run the following command in a separate copy. It rewrites the
processed data, models and evaluation results.

```sh
uv run --python 3.10 --with-requirements requirements.txt python run_pipeline.py
```

## Data

Moro, S., Rita, P., & Cortez, P. (2014). [Bank Marketing](https://doi.org/10.24432/C5K306).
UCI Machine Learning Repository. The dataset is distributed under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

We use the 45,211 rows in `bank-full.csv`. A stratified split with seed 42
reserves 9,043 rows for testing. Preprocessing is fitted on the 36,168 training
rows. Call duration is excluded because it is unknown before the call.
