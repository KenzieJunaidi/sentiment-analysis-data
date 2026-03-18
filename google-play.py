from google_play_scraper import reviews, Sort
import pandas as pd

def scrape(app_id, total=200):
    all_reviews = []
    count = 0
    continuation_token = None
    
    while count < total:
        result, continuation_token = reviews(
            app_id,
            lang='id',
            country='id',
            sort=Sort.NEWEST,
            count=200,
            continuation_token=continuation_token
        )

        if not result:
            break

        for r in result:
            all_reviews.append({
                "text": r['content'],
                "rating": r['score'],
                "date": r['at']
            })
        
        count += len(result)

        if continuation_token is None:
            break

    return pd.DataFrame(all_reviews)

def clean(df):
    df = df[df['text'].str.split().str.len() >= 5]
    df = df.dropna(subset=['text'])
    df = df.drop_duplicates(subset=['text'])

    return df

# Main
app_id = "com.shopee.id"  # Shopee Indonesia
df = scrape(app_id, total=2000)
df = clean(df)
df.to_csv("google_play_reviews.csv", index=False)