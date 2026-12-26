# prepare_data.py - read the Tetouan csv and build the features for our model
import pandas as pd
CSV_PATH = "data/tetouan_power.csv"
# Ramadan 2017 in Morocco (we checked the dates on 22/12)
RAMADAN_START = "2017-05-27"
RAMADAN_END = "2017-06-25"
# the 5 weather columns, with the same names as in our API
FEATURES_WEATHER = ["temperature", "humidity", "wind_speed", "general_diffuse_flows", "diffuse_flows"]
# the columns we build from the date for the model
# (no month: the test months october-december are never seen in training, so month makes the model worse)
FEATURES_DATE = ["hour", "day_of_week", "is_weekend", "is_ramadan"]
FEATURES = FEATURES_WEATHER + FEATURES_DATE
TARGET = "power_kw"
def load_data(path=CSV_PATH):
    # read the csv and change the column names to simple names
    df = pd.read_csv(path)
    df = df.rename(columns={
        "Datetime": "datetime",
        "Temperature": "temperature",
        "Humidity": "humidity",
        "WindSpeed": "wind_speed",
        "GeneralDiffuseFlows": "general_diffuse_flows",
        "DiffuseFlows": "diffuse_flows",
        "PowerConsumption_Zone1": "power_kw",  # we predict zone 1 only
    })
    # the date is like 1/1/2017 0:00 (month/day/year)
    df["datetime"] = pd.to_datetime(df["datetime"], format="%m/%d/%Y %H:%M")
    return df
def add_date_features(df):
    # build the date features: the model cannot read a date directly
    df["hour"] = df["datetime"].dt.hour
    df["day_of_week"] = df["datetime"].dt.day_of_week          # 0 = monday, 6 = sunday
    df["month"] = df["datetime"].dt.month
    df["is_weekend"] = (df["day_of_week"] >= 5).astype(int)  # saturday or sunday
    # 1 if the day is in Ramadan, else 0
    day = df["datetime"].dt.normalize()
    df["is_ramadan"] = day.between(RAMADAN_START, RAMADAN_END).astype(int)
    return df
def split_by_time(df):
    # time split: we train on the past and test on the future (no random split for time data)
    train = df[df["datetime"] < "2017-10-01"]   # january to september
    test = df[df["datetime"] >= "2017-10-01"]   # october to december
    return train, test
if __name__ == "__main__":
    # quick check when we run the file alone
    data = add_date_features(load_data())
    train, test = split_by_time(data)
    print("rows:", len(data), "| train:", len(train), "| test:", len(test))
    print("ramadan rows:", data["is_ramadan"].sum())
    print(data[FEATURES + [TARGET]].head())