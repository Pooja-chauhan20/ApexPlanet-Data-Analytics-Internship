# Data Dictionary: Sales Dataset

This data dictionary provides a comprehensive overview of the variables included in the dataset for Task 1 of the Data Analytics Internship.

| Column Name | Data Type | Description | Business Relevance |
| :--- | :--- | :--- | :--- |
| **Order_ID** | String | Unique identification number for each order. | Essential for tracking individual transactions and identifying duplicate records. |
| **Order_Date** | Datetime | The specific date when the order was placed. | Crucial for time-series analysis, tracking seasonal trends, and calculating monthly sales. |
| **Customer_ID** | String | Unique identifier assigned to each customer. | Helps in tracking customer behavior, repeat purchases, and retention rates. |
| **Customer_Age** | Integer | The age of the customer making the purchase. | Useful for demographic segmentation and targeted marketing campaigns. |
| **Gender** | String | The gender of the customer (e.g., Male, Female). | Helps in understanding product preferences across different demographic groups. |
| **City** | String | The city where the customer is located/order was placed. | Important for geographical sales analysis and evaluating regional performance. |
| **Product** | String | The specific item or product sold in the transaction. | Identifies best-selling items and helps in inventory planning. |
| **Category** | String | The broader classification of the product (e.g., Grocery, Education, Electronic). | Useful for evaluating category-level revenue and business performance. |
| **Quantity** | Integer | The number of units of the product purchased in the order. | Required for demand forecasting and inventory management. |
| **Unit_Price** | Float | The selling price of a single unit of the product. | Helps in analyzing price points, customer affordability, and profit margins. |
| **Total_Sales** | Float | The total revenue generated from the order (Quantity * Unit_Price). | The primary Key Performance Indicator (KPI) for evaluating business revenue and growth. |
