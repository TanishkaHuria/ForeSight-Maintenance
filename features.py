def add_features(X):
    X = X.copy()
    X["power"] = X["Torque [Nm]"] * X["Rotational speed [rpm]"] * 2 * 3.1416 / 60
    X["temp_gap"] = X["Process temperature [K]"] - X["Air temperature [K]"]
    X["strain"] = X["Torque [Nm]"] * X["Tool wear [min]"]
    return X