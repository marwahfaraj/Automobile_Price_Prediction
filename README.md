# Automobile Price Prediction

![Car](data/image/car_pic.png)

---

## Marwah Faraj

[LinkedIn](https://www.linkedin.com/in/marwah-faraj-4272b4203/) | [GitHub](https://github.com/marwahfaraj) | Email: marwah.faraj777@gmail.com

[Automobile Dataset](https://www.kaggle.com/toramky/automobile-dataset) | [Project Presentation](https://docs.google.com/presentation/d/1G8wWIvu87-hp_G9o6djAa4zj3Dws-9EIiR377FOOcCs/edit?usp=sharing)

---

# Table of Contents
- [Run the notebook](#run-the-notebook)
1. [Background and Motivation](#background-and-motivation)
2. [Data](#data)
3. [Pipeline](#pipeline)
4. [Exploration](#exploration)
5. [Visualization](#visualization)
6. [Machine Learning](#machine-learning)
7. [Conclusions](#conclusions)
8. [Further Study](#further-study)

## Run the notebook

From the repository root, set up a Python 3.11 or newer environment and launch JupyterLab.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m jupyterlab
```

Open `notebooks/car.ipynb`, select the Python 3 kernel for this environment,
and run all cells in order. The CSV is included in the repository.

To check the bundled CSV before opening Jupyter, run
`python scripts/validate_dataset.py`. The check uses only the standard
library and accepts a path to an alternate CSV as an optional argument.

## Background and Motivation

This dataset contains information from the 1985 Ward's Automotive Yearbook, focusing on used cars. The aim is to analyze factors affecting the price estimation process.

---

## Data

This dataset includes information from 1985 Ward's Automotive Yearbook. It comprises three entities: 
1. Specifications of autos in terms of various characteristics.
2. Assigned insurance risk rating.
3. Normalized losses in use compared to other cars.

## Pipeline

The [source CSV](data/Automobile_data.csv) contains 205 rows and 26 columns. The analysis and model comparison are in the [Jupyter notebook](notebooks/car.ipynb). The pipeline uses pandas, NumPy, SciPy, Matplotlib, and seaborn.

---

## Exploration

The raw CSV uses `?` to mark missing values. The exploratory analysis also found unexpected data types and numerical values represented as text.

## Visualization

### Price Estimation

Factors affecting car price include brand, performance, and features. 

- Distribution of car prices:
  ![Price Distribution](data/image/price_distribution.png)

- Car count by manufacturer:
  ![Car Count](data/image/car_count.png)

- Distribution of Japanese cars:
  ![Japanese Cars](data/image/japanese_cars.png)

### The Make Factor

- Median prices by manufacturer:
  ![Median Price](data/image/median_price.png)

### The Performance Factor

- Correlation between engine size, curb weight, cylinders, and horsepower:
  ![Correlation Map](data/image/zoomed_map.png)

- Price correlation with horsepower and engine size:
  ![Price vs. Horsepower and Engine Size](data/image/price_horsepwer_enginsize_corr.png)

### The Feature Factor

- Price correlation with drive wheel type:
  ![Drive Wheel Correlation](data/image/drive_wheel_corr.png)

- Price correlation with fuel type:
  ![Fuel Type](data/image/fuel_type.png)

## Insurance Risk by Price Group

The notebook compares the recorded insurance risk rating (`symboling`) for
cars priced at or below $6,298 and cars above that threshold. The original
two-sided Mann–Whitney U test reported a p-value of 0.037. The rating is an
insurance risk measure. The dataset has no direct measure of crash safety.

![High vs. Low Price](data/image/high_low_price.png)

## Machine Learning

The notebook compares all regressors on the same 25% holdout split with
`random_state=0`. On that split, random forest had the highest R² (0.874),
compared with −0.021 for the baseline that predicts the training-set mean.
These scores describe one split of this historical dataset.

The image below shows the original comparison. Run the notebook to
generate the current table with the baseline.

![Original model score table](data/image/score_table.png)

## Conclusions

- The two price groups differ in their recorded insurance risk ratings.
- Price is strongly related to brand, performance, and specifications.
  - Brand: Jaguar is the most expensive.
  - Performance: Increasing engine size and horsepower correlates with higher prices.
  - Specifications: Rear-wheel drive cars are more expensive, and curb weight influences price, especially with diesel fuel types.
- Random forest had the highest held-out R² among the models compared.

## Further Study

- Apply deep learning algorithms for price prediction.
- Explore price differences between Japanese and non-Japanese cars.
