from utils.spark_utils import create_spark_session
from pyspark.sql.functions import *
from pyspark.sql.types import StructType, StructField , StringType


def run_silver_stores(spark):

  bronze_stores_df = spark.read.parquet("data/bronze/stores")
  # bronze_stores_df.show()
  # bronze_stores_df.printSchema()

  silver_stores_df = (
                      bronze_stores_df\
                          .withColumn("store_name" , trim("store_name"))\
                          .withColumn("city" , trim("city"))\
                          .withColumn("state" ,trim("state"))\
                          .withColumn("manager_name" , trim("manager_name"))\
                          .withColumn("source_system" ,lower(trim("source_system"))) 
                  )

  silver_stores_df = silver_stores_df.dropDuplicates(["store_id"])

  silver_stores_df.show()

  silver_stores_df.write.mode("overwrite").parquet("data/silver/stores")

  print("silver stores created")




if __name__ == "__main__":

  spark = create_spark_session("silver store creation") 

  print("spark started") 

  run_silver_stores(spark)

  spark.stop()