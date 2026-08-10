from utils.spark_utils import create_spark_session
from pyspark.sql.functions import *
from pyspark.sql import types


def run_silver_sales(spark):


    silver_sales_df = spark.read.parquet("data/bronze/sales_transactions")
    silver_customer_df = spark.read.parquet("data/silver/customers")
    silver_customer_df = silver_customer_df.select("city" , "customer_id" , "customer_name" , "email" ,"state" ,"signup_date" , "region")



    # 1. Standardization:--
    silver_sales_df = silver_sales_df.withColumn("source_system" , lower(trim("source_system") ))

    # 2. Data-type validation:--


    # 3. Data-quality checks:--
    bad_condition = (
        (col("transaction_id").isNull())
        | (col("customer_id").isNull())
        | (col("product_id").isNull())
        | (col("store_id").isNull())
        | (col("quantity") <= 0)
        | (col("sale_amount") < 0)
    )

    bad_records = (
        silver_sales_df
        .filter(bad_condition)
    )

    bad_records.write \
        .mode("append") \
        .parquet("data/bad_records")




    valid_sales_df = (
        silver_sales_df
        .filter(~bad_condition)
    )



    # 4. Duplicate removal:---
    valid_sales_df = valid_sales_df.dropDuplicates(["transaction_id"])





    # 5. Enrichment:---
    # with customer join 

    silver_sales_df = valid_sales_df.join(broadcast(silver_customer_df) , on="customer_id" , how= "inner")

    silver_sales_df.show()

    silver_sales_df.write.mode("overwrite").parquet("data/silver/sales")

    print("silver sales created")


if __name__ == "__main__":

  spark = create_spark_session("silver ssales creation") 

  print("spark started") 

  run_silver_sales(spark)

  spark.stop()





