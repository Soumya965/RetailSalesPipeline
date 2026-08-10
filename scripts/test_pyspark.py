from pyspark.sql import SparkSession

spark = (
    SparkSession.builder
    .appName("RetailSalesPipeline")
    .master("local[*]")
    .config("spark.driver.memory", "2g")
    .getOrCreate()
)

print("=" * 50)
print("Spark Version :", spark.version)
print("Master        :", spark.sparkContext.master)
print("Application   :", spark.sparkContext.appName)
print("Default Parallelism :", spark.sparkContext.defaultParallelism)
print("=" * 50)

spark.stop()