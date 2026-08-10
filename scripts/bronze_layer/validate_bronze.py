from pyspark.sql import SparkSession

spark = (
    SparkSession.builder\
    .appName("read and valdiatem bronze ingested file ")\
    .getOrCreate()
    
)

df = spark.read.parquet("data/bronze/customers")

# df.show()
df.count()
df.printSchema()

# Keep application alive
input("Press Enter to stop Spark...")

spark.stop()

print("validation successful")