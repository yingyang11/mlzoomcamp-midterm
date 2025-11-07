import pickle

import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.feature_extraction import DictVectorizer
from sklearn.model_selection import train_test_split


def main():
    data = pd.read_csv("./diabetes.csv")
    data.columns = list(map(str.lower, data.columns))

    outcome = data.outcome
    data = data.drop(columns=["outcome"])

    data_train, data_other, outcome_train, outcome_other = train_test_split(
        data, outcome, train_size=0.6
    )
    data_test, data_val, outcome_test, outcome_val = train_test_split(
        data_other, outcome_other, train_size=0.5
    )

    dv = DictVectorizer(sparse=False)

    dicts = data_train.to_dict(orient="records")
    # dicts_test = data_test.to_dict(orient="records")
    # dicts_val = data_val.to_dict(orient="records")

    X_train = dv.fit_transform(dicts)
    y_train = outcome_train.values
    # X_test = dv.transform(dicts_test)
    # y_test = outcome_test.values
    # X_val = dv.transform(dicts_val)
    # y_val = outcome_val.values

    random_model = RandomForestRegressor(max_depth=5)
    random_model.fit(X_train, y_train)

    with open("model.pkl", "wb") as f_out:
        pickle.dump((dv, random_model), f_out)

    print("model saved to model.pkl")


if __name__ == "__main__":
    main()
