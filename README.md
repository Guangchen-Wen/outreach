# Outreach · AIT201

**Can the bank identify likely term-deposit subscribers before calling?**

We compared six classifiers on the same 9,043 customers. Random Forest identified 623 of 1,058 subscribers while flagging 1,630 customers for a call.

## Open the project

[Download the ZIP](https://github.com/Guangchen-Wen/outreach/archive/refs/heads/main.zip), extract the whole folder, then double-click **one** file.

| To do this | Open |
| --- | --- |
| Review the results immediately, even offline | **Results.html** |
| Run the interactive dashboard on macOS | **Start Mac.command** |
| Run the interactive dashboard on Windows | **Start Windows.bat** |

The first interactive launch needs internet access and can take a few minutes. Windows (x64) and macOS automatically prepare a separate Python 3.10 runtime for the saved models. Keep your existing Python, including 3.13. If your network blocks the installer, install [uv](https://docs.astral.sh/uv/getting-started/installation/) and reopen the launcher. The browser opens when the server is ready. Keep the terminal open and press Ctrl+C when finished.

If no tab appears, open the **Dashboard ready** link printed in the terminal. If your Mac did not preserve the file's execute permission, open Terminal in the extracted folder and run `sh "Start Mac.command"`. All code, data and fitted models are inside `project/`. No retraining is needed.

## A one-minute demonstration

1. Drag the threshold from **50% to 40%**. The default customer moves to high priority. The predicted probability stays at **44.5%**.
2. Open **Campaign results**. Recall rises as more customers qualify for calls.
3. **Pin prediction**, select the pencil beside the customer and change a field. **Why this score?** shows the contributions behind the updated prediction.

![Outreach prediction screen](project/docs/prediction.png)

## Reading the results

An always-negative classifier gets 88.3% accuracy but finds no subscribers. Random Forest and SVM are nearly tied on F1 (0.4635 and 0.4633). Gradient Boosting captures 66 more subscribers than Random Forest at the cost of 425 additional flagged customers. The preferred trade-off depends on call capacity.

- [Model scores](project/outputs/evaluation/model_summary.csv) and [individual predictions](project/outputs/evaluation/holdout_predictions.csv) use the saved classifications. The live slider does not change them.
- [Split and preprocessing](project/data/processed/metadata.json) document the stratified split, seed 42, and the 36,168 training rows. We excluded call duration and fitted transformations on the training set only.
- [Training-set analysis](project/outputs/eda/figures/) and [model selection](project/outputs/model_tuning/) show the analysis behind the demo.

This retrospective test does not establish the effect of calling a customer. SHAP describes model behaviour. The SVM displays an uncalibrated score.

<details>
<summary>Code map and reproduction commands</summary>

| Inside project/ | Purpose |
| --- | --- |
| [src/data_preparation.py](project/src/data_preparation.py) and [src/eda.py](project/src/eda.py) | Validate, split, transform and explore the data |
| [run_pipeline.py](project/run_pipeline.py) and [src/](project/src/) | Tune and train classifiers, evaluate predictions and compute SHAP values |
| [dashboard.py](project/dashboard.py) and [studio/](project/studio/) | Connect the model to the interactive interface |
| [tests/](project/tests/) | Check the split, saved models, application and explanations |

With uv installed, run from the extracted folder.

```sh
cd project
uv run --python 3.10 --with-requirements requirements.txt python -m unittest discover -s tests
```

To retrain, run the following command from `project/` **in a separate copy**. It replaces processed data, fitted models and evaluation files. Results.html is a snapshot of the submitted run.

```sh
uv run --python 3.10 --with-requirements requirements.txt python run_pipeline.py
```

</details>

## Data

Moro, S., Rita, P., & Cortez, P. (2014). [Bank Marketing](https://doi.org/10.24432/C5K306). UCI Machine Learning Repository. We split and transformed the 45,211 rows of `bank-full.csv`. The dataset is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
