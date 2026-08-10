from utils.spark_utils import create_spark_session
from pyspark.sql.functions import *
from pyspark.sql.types import StructType, StructField , StringType



def run_silver_customers(spark):
        
    bronze_df = spark.read.parquet("data/bronze/customers")

    # bronze_df.show()
    # bronze_df.printSchema()

    silver_df = (
                bronze_df.withColumn("customer_name" , trim(col("customer_name")))\
                .withColumn("email" , lower(trim(col("email"))))\
                .withColumn("source_system" , lower(trim(col("source_system"))))\
                .withColumn("city" , trim(col("city")))
                )

    silver_df = silver_df.dropDuplicates(["customer_id"])




    region_schema = StructType([
        StructField("city" , StringType() , False),
        StructField("region", StringType(), False)
    ])

    region_data = [
        ("Hyderabad", "South"),
        ("Bengaluru", "South"),
        ("Chennai", "South"),
        ("Delhi", "North"),
        ("Jaipur", "North"),
        ("Pune", "West"),
        ("Kolkata", "East"),
        ("Mumbai", "West")
    ]

    region_df = spark.createDataFrame(data=region_data, schema=region_schema)
    # region_df.show()

    # Enriching the silver layer with region 
    silver_df = silver_df.join(broadcast(region_df), on="city" , how="left")

    silver_df.explain()
    silver_df.printSchema()

    # Check whether all cities got their regions or not 
    silver_df.filter(col("region").isNull()).show()


    # Checking for the distribution region wise if any skew possible
    silver_df.groupBy("region").agg(count("city").alias("region_wise_count")).show()


    silver_df.write.mode("overwrite")\
                .parquet("data/silver/customers")

    print("Silver customer transformation completed")



if __name__ == "__main__":

    spark = create_spark_session("silver customer creation")

    print("spark created")

    run_silver_customers(spark)

    spark.stop()