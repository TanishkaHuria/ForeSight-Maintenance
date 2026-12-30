# ForeSight Maintenance: AI-Powered Predictive Maintenance

An AI-powered predictive maintenance system that turns sensor data into decisive action: it detects equipment at risk of failure, reveals what drives each alert, prioritises repairs by expected financial loss and issues ready-to-use work orders.

## Features
- Failure risk score from a Random Forest model
- Shows which sensor readings influence the score
- Ranks machines by expected downtime loss (risk × downtime cost)
- Creates downloadable work orders

## Tech stack
Python, pandas, scikit-learn, FastAPI, Streamlit

## Project structure
- `ai4i2020.csv`: dataset
- `features.py`: adds power, temperature gap and strain
- `train.py`: trains, tests and saves the model
- `api.py`: back end
- `app.py`: front end

## How it works
1. The user enters sensor readings in the app.
2. The app sends them to the FastAPI back end.
3. The model returns a risk score and the main influencing readings.
4. The app shows the result, repair ranking or work order.

## How to run
Commands are for Windows.

Install the libraries:

    py -m pip install pandas scikit-learn fastapi uvicorn streamlit requests

Train the model (creates `model.pkl`):

    py train.py

Start the back end:

    py -m uvicorn api:app --reload

In a second terminal, start the front end:

    py -m streamlit run app.py

## Results
Tested on 2,000 readings, including 68 failures.

| Model | Recall | Precision |
|---|---|---|
| Sensor readings only | 0.65 | 0.67 |
| With engineered features | 0.84 | 0.84 |

## Dataset
AI4I 2020 Predictive Maintenance Dataset, from the UCI Machine Learning Repository.

## Limitations
- The dataset is synthetic, so results may not hold on real machines
- Results come from a single train/test split
- Predicts risk from current readings, not time until failure
- Explanations show model behaviour, not proven physical causes
- Downtime costs are sample values

## Future scope
- Live sensor data
- Work orders written using IBM Granite on watsonx
- Testing on real machine data
