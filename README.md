# 📊 Sales Data Analytics on AWS  

🚀 **End-to-End Cloud Analytics Pipeline with AWS Glue, Athena, and QuickSight**  

This project processes raw sales data, transforms it into analytics-ready format, and visualizes trends & anomalies — all in the AWS cloud.  

---

## 🏗 Architecture  

![AWS Architecture](./architecture_diagram.png)  
*Full serverless pipeline from S3 to QuickSight*  

---

## 🔹 Features  
- Automated schema discovery with AWS Glue  
- SQL-based transformation with Amazon Athena  
- Interactive dashboards with Amazon QuickSight  
- Anomaly detection for revenue patterns  
- Q&A natural language queries for business users  

---

## 🛠 AWS Services Used  
- **Amazon S3** – Data lake storage  
- **AWS Glue** – Schema crawler & Data Catalog  
- **Amazon Athena** – Serverless SQL querying  
- **Amazon QuickSight** – Dashboard & analytics  

---

## 📂 Dashboard Sheets  
1. Sales Overview  
2. Product-Wise Sales  
3. Time-Based Trends  
4. Anomaly Detection  

---

## 📈 Data Flow  
1. Upload JSON sales data to S3.  
2. Run Glue Crawler → Create Data Catalog Table.  
3. Query with Athena → Flatten data.  
4. Connect QuickSight → Build dashboards.  

---

## 🔮 Future Improvements  
- Automate pipeline triggers with EventBridge + Lambda  
- Add predictive analytics with AWS Forecast  
- Integrate with marketing & inventory datasets  

---