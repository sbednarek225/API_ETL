import pandas as pd
import requests
import sqlite3

def extract():
    print("Fetching data from API...")
    url = "https://jsonplaceholder.typicode.com/users"
    response = requests.get(url)
    response.raise_for_status()  #error 
    data = response.json()
    return pd.DataFrame(data)
def transform(df):
    print("Transforming data...")

    # (city from address)
    df["city"] = df["address"].apply(lambda x: x["city"] if isinstance(x, dict) else None)

    # select useful columns
    df = df[["id", "name", "email", "city"]]

    #cleaning
    df = df.dropna()
    df["name"] = df["name"].str.strip()

    return df
def load(df):
    print("Saving to database...")
    conn = sqlite3.connect("api_data.db")
    df.to_sql("users", conn, if_exists="replace", index=False)
    conn.close()
    
def analyze():

    print("Running analysis...")
    conn = sqlite3.connect("api_data.db")

    query = """
    SELECT city, COUNT(*) as user_count
    FROM users
    GROUP BY city
    ORDER BY user_count DESC
    """

    result = pd.read_sql(query, conn)
    print(result)

    conn.close()

def main():
    df = extract()
    df = transform(df)
    load(df)
    analyze()

if __name__ == "__main__":
    main()