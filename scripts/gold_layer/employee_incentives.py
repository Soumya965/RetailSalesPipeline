# import os
from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.types import StructType, StructField , StringType
from pyspark.sql.window import Window
import os
import sys

os.environ["PYSPARK_PYTHON"] = sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable

os.environ["HADOOP_HOME"] = "C:\\hadoop"
os.environ["hadoop.home.dir"] = "C:\\hadoop"

spark = ( 
            SparkSession.builder\
                .appName("Gold layer ingestion and aggregation")\
                .getOrCreate() 
            )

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

sales_df.printSchema()