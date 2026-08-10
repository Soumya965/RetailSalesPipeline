from utils.spark_utils import create_spark_session
from pyspark.sql.functions import *
from pyspark.sql.types import StructType, StructField , StringType
from pyspark.sql.window import Window

def run_customer_retention_store_monthly(spark):

    silver_stores_df = spark.read.parquet("data/silver/stores")
    silver_stores_df = silver_stores_df.select("store_id" , "store_name" ,"manager_name", "opening_date")
    # silver_stores_df.printSchema()
    silver_products_df = spark.read.parquet("data/silver/products")
    silver_products_df = silver_products_df.select("product_id" , "product_name" ,"category" ,"brand" ,"price" )
    # silver_products_df.printSchema()
    silver_sales_df = spark.read.parquet("data/silver/sales")
    silver_sales_df = silver_sales_df.select("customer_id" , "transaction_id" , "product_id" ,"store_id" ,"quantity" ,"sale_amount" ,"transaction_date" ,"city" ,"customer_name" ,"email" ,"state" , "region" )
    # silver_sales_df.printSchema()

    result = silver_sales_df.join(silver_products_df , on="product_id" , how="left") 
    sales_df = result.join(silver_stores_df , on="store_id" , how="left") 




    # sales_df.printSchema()




    customer_monthly = (
        sales_df
        .withColumn(
            "transaction_month",
            date_format(col("transaction_date"), "yyyy-MM")
        )
        .select(
            "store_id",
            "store_name",
            "customer_id",
            "customer_name",
            "transaction_month"
        )
        .dropDuplicates()
    )


    window = Window.partitionBy(
        "store_id",
        "store_name",
        "customer_id",
        "customer_name"
    ).orderBy("transaction_month")


    result = (
        customer_monthly
        .withColumn(
            "first_purchase_month",
            min(col("transaction_month")).over(window)
        )
        .withColumn(
            "next_purchase_month",
            lead(col("transaction_month")).over(window)
        )
        .withColumn(
            "flag",
            when(
                months_between(
                    col("next_purchase_month"),
                    col("transaction_month")
                ) == 1,
                1
            ).otherwise(0)
        )
        .select(
            "store_id",
            "store_name",
            "customer_id",
            "customer_name",
            "transaction_month",
            "first_purchase_month",
            "next_purchase_month",
            "flag"
        )
    )


    # result.show()

    retention_df = (
        result
        .groupBy(
            "transaction_month",
            "store_id",
            "store_name"
        )
        .agg(
            count_distinct("customer_id").alias("active_customers"),
            sum("flag").alias("retained_customers")
        )
        .withColumn(
            "retention_rate",
            round(
                (col("retained_customers") / col("active_customers")) * 100,
                2
            )
        )
        .orderBy(
            "transaction_month",
            "store_id"
        )
    )

    retention_df.show()

    retention_df.write.mode("overwrite")\
                        .parquet("data/gold/customer_retention")


    print("customer retention created")


if __name__ == "__main__":

    spark = create_spark_session("customer retention creation")

    print("spark started")

    run_customer_retention_store_monthly(spark)

    spark.stop()
