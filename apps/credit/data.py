from sklearn.datasets import fetch_openml


<<<<<<< HEAD
def load_credit_data():
=======
def load_credit_data(): 
>>>>>>> origin/main
    """Download the German credit table and add a 0/1 target column."""
    data = fetch_openml("credit-g", version=1, as_frame=True)
    df = data.frame
    df["is_bad"] = (df["class"] == "bad").astype(int)
    df = df.drop(columns=["class"])
    return df


if __name__ == "__main__":
    df = load_credit_data()
    print(df.shape)
