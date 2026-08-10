from utils.spark_utils import create_spark_session
from config.config import MYSQL_JDBC_URL, MYSQL_CONNECTION_PROPERTIES
from pyspark.sql.functions import current_timestamp,lit


def run_bronze_products(spark):

    products_df = (
        spark.read
        .jdbc(
            url=MYSQL_JDBC_URL,
            table="products",
            properties=MYSQL_CONNECTION_PROPERTIES

        )
    )

    bronze_products_df = (
        products_df
        .withColumn(
            "ingestion_timestamp",
            current_timestamp()
        )
        .withColumn(
            "source_system",
            lit("retail_oltp")
        )
    )

    bronze_products_df.show(5)

    bronze_products_df.printSchema()

    bronze_products_df.write.mode("overwrite")\
                    .parquet("data/bronze/products")

    print("Bronze products ingestion completed")



if __name__ == "__main__":

    spark = create_spark_session("Bronze stores Ingestion")

    print("spark created")

    run_bronze_products(spark)

    spark.stop()

    print("spark stopped")

    