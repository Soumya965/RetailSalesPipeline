
from utils.spark_utils import create_spark_session

# Bronze layer
from scripts.bronze_layer.bronze_customers import run_bronze_customers
from scripts.bronze_layer.bronze_products import run_bronze_products
from scripts.bronze_layer.bronze_sales_transactions import run_bronze_sales
from scripts.bronze_layer.bronze_stores import run_bronze_stores

# Silver layer
from scripts.silver_layer.silver_customers import run_silver_customers
from scripts.silver_layer.silver_products import run_silver_products
from scripts.silver_layer.silver_sales import run_silver_sales
from scripts.silver_layer.silver_stores import run_silver_stores

# Gold layer
from scripts.gold_layer.sales_summary import run_sales_summary
from scripts.gold_layer.customer_retention_store_monthly import (
    run_customer_retention_store_monthly
)
from scripts.gold_layer.product_performance import run_product_performance


def main():

    spark = create_spark_session("Retail Sales Pipeline")

    print("======================================")
    print("     RETAIL SALES PIPELINE STARTED")
    print("======================================")

    try:

        # ==============================
        # BRONZE LAYER
        # ==============================

        print("\nStarting Bronze Layer...")

        run_bronze_customers(spark)
        run_bronze_products(spark)
        run_bronze_stores(spark)
        run_bronze_sales(spark)

        print("Bronze Layer completed successfully.")


        # ==============================
        # SILVER LAYER
        # ==============================

        print("\nStarting Silver Layer...")

        run_silver_customers(spark)
        run_silver_products(spark)
        run_silver_stores(spark)
        run_silver_sales(spark)

        print("Silver Layer completed successfully.")


        # ==============================
        # GOLD LAYER
        # ==============================

        print("\nStarting Gold Layer...")

        run_sales_summary(spark)
        run_customer_retention_store_monthly(spark)
        run_product_performance(spark)

        print("Gold Layer completed successfully.")


        print("\n======================================")
        print("     RETAIL SALES PIPELINE COMPLETED")
        print("======================================")


    except Exception as e:

        print("\n======================================")
        print("     RETAIL SALES PIPELINE FAILED")
        print("======================================")

        print(f"Error: {e}")

        raise


    finally:

        spark.stop()

        print("\nSpark session stopped.")


if __name__ == "__main__":
    main()

