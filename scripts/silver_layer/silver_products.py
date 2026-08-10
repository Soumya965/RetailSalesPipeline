from utils.spark_utils import create_spark_session
from pyspark.sql.functions import *
from pyspark.sql.types import StructType, StructField , StringType



def run_silver_products(spark):
      
  bronze_products_df = spark.read.parquet("data/bronze/products")
  # bronze_products_df.show()
  # bronze_products_df.printSchema()

  silver_products_df = (
                      bronze_products_df\
                          .withColumn("product_name" , trim("product_name"))\
                          .withColumn("category" , lower(trim("category")))\
                          .withColumn("brand" ,trim("brand"))
                  )

  bad_condition = (
                  ( col("product_id").isNull() )
                |(col("product_name").isNull()) 
                |(col("category").isNull()) 
                |(col("brand").isNull()) 
                |(col("price") <=0 ) 
  )

  bad_records = silver_products_df.filter(bad_condition)
  bad_records.write.mode("append").parquet("data/bad_records")

  valid_products_df = silver_products_df.filter(~bad_condition)

  silver_products_df = valid_products_df.dropDuplicates(["product_id"])

  silver_products_df.show()

  silver_products_df.write.mode("overwrite").parquet("data/silver/products")

  print("silver products created")


if __name__ == "__main__":

    spark = create_spark_session("silver products creation")

    print("spark started")

    run_silver_products(spark)

    spark.stop()
