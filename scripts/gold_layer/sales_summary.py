from utils.spark_utils import create_spark_session
from pyspark.sql.functions import *
from pyspark.sql.types import StructType, StructField , StringType
from pyspark.sql.window import Window



def run_sales_summary(spark):
        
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

    window = Window.partitionBy("transaction_date")
    daily_store_product_sales_df = (
                    sales_df.groupBy("transaction_date" ,"store_id" ,"store_name" ,"product_id" ,"product_name" ,"category" ,"brand")\
                            .agg( 
                                count("transaction_id").alias("total_transactions"),
                                sum("quantity").alias("units_sold"),
                                sum("sale_amount").alias("revenue"),
                                avg("sale_amount").alias("avg_transactional_value")
                            )
                        )
    daily_store_product_sales_df.show()

    daily_store_product_sales_df.write.mode("overwrite")\
                                    .parquet("data/gold/sales_summary")

    print("sales summary created")

if __name__ == "__main__":

    spark = create_spark_session("sale summary creation")

    print("spark started")

    run_sales_summary(spark)

    spark.stop()




