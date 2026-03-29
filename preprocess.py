import pandas as pd



def get_dataset():
    df = pd.read_csv("reviews_data.csv")
    df = df.drop(columns = ["name", "Image_Links"])
    df = df[df['Rating'].notna()]

    return df
