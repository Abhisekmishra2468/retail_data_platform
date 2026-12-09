import pandas as pd
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def extract_sales():
    logging.info("Starting sales extraction...")
    data = {
        'store_id': [101, 101, 102, 102, 103, 103],
        'item_id': ['SKU-1001', 'SKU-1002', 'SKU-1001', 'SKU-1003', 'SKU-1002', 'SKU-1001'],
        'qty': [10, 5, 8, -2, 12, 0],
        'amount': [999.0, 499.0, 799.0, 199.0, 1199.0, 0],
        'sale_date': ['2026-12-09'] * 6
    }
    df = pd.DataFrame(data)
    logging.info(f"Extracted {len(df)} rows")
    print(df)
    return df

def validate_sales(df):
    logging.info("Validating data...")
    
    # Rule 1: qty < 0 is bad
    bad_qty = df[df['qty'] < 0]
    print(f"\nBad Qty Rows: {len(bad_qty)}")
    print(bad_qty)

    # Rule 2: amount = 0 but qty > 0 is suspicious
    zero_amount = df[(df['amount'] == 0) & (df['qty'] > 0)]
    print(f"\nZero Amount Rows: {len(zero_amount)}")

    # Rule 3: qty = 0 - drop
    clean_df = df[df['qty'] > 0]
    clean_df.to_csv('python/clean_sales.csv', index=False)
    logging.info(f"Saved {len(clean_df)} clean rows to clean_sales.csv")
    return clean_df

if __name__ == "__main__":
    df = extract_sales()
    clean_df = validate_sales(df)
    print("\nDay 2 Done - Clean Data Ready")
    print(clean_df)