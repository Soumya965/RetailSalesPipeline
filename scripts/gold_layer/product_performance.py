from utils.spark_utils import create_spark_session
from pyspark.sql.functions import *
from pyspark.sql.types import StructType, StructField , StringType
from pyspark.sql.window import Window

def run_product_performance(spark):
        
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

    product_wise_sales_df= (
        sales_df.groupBy("product_id" ,"product_name")\
            .agg(
                count_distinct("transaction_id").alias("total_transactions") ,
                sum("quantity").alias("product_units_sold")  ,
                sum("sale_amount").alias("product_revenue")
                
                )\
            .withColumn("avg_transaction_value" , round( (col("product_revenue")* 1.0 / col("total_transactions") ),2))

    )
    product_wise_sales_df.show()

    product_category_sales_df= (
        sales_df.groupBy("category")\
            .agg(
                count_distinct("transaction_id").alias("category_total_transactions") ,
                sum("quantity").alias("category_products_sold")  ,
                sum("sale_amount").alias("product_category_revenue")
                
                )\
            .withColumn("avg_transaction_value" , round( (col("product_category_revenue")* 1.0 / col("category_total_transactions") ),2))

    )

    product_category_sales_df.show()

    brand_sales_performance_df= (
        sales_df.groupBy("brand")\
            .agg(
                count_distinct("transaction_id").alias("brand_total_transactions") ,
                sum("quantity").alias("brand_products_sold")  ,
                sum("sale_amount").alias("brand_revenue")
                
                )\
            .withColumn("avg_transaction_value" , round( (col("brand_revenue")* 1.0 / col("brand_total_transactions") ),2))

    )

    brand_sales_performance_df.show()


    brand_sales_performance_df.write.mode("overwrite")\
                                .parquet("data/gold/brand_sales_performance")

    product_category_sales_df.write.mode("overwrite")\
                                .parquet("data/gold/product_category_performance")

    product_wise_sales_df.write.mode("overwrite")\
                                .parquet("data/gold/product_wise_sales_performance")

    print("product performance created")

if __name__ == "__main__":

    spark = create_spark_session("product performance creation")

    print("spark started")

    run_product_performance(spark)

    spark.stop()