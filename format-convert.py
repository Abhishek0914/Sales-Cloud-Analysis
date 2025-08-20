import pandas as pd

csv_file_path = '/Users/abhishekbohra/Downloads/sales-analysis-cloud-analytics/retail_store_inventory.csv'
df = pd.read_csv(csv_file_path)


json_file_path = 'simulated_sales.json'
df.to_json(json_file_path, orient='records', indent=4)

print(f"\n✅ File saved as {json_file_path}")
