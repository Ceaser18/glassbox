from sklearn.datasets import fetch_openml


def load_credit_data():
    data = fetch_openml("credit-g", version=1, as_frame=True)
    df = data.frame
    df["is_bad"] = (df["class"] == "bad").astype(int)
    df = df.drop(columns=["class"])
    return df


if __name__ == "__main__":
    df = load_credit_data()
    print(df.shape)
