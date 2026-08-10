from utils.spark_utils import create_spark_session
from config.config import MYSQL_JDBC_URL, MYSQL_CONNECTION_PROPERTIES
from pyspark.sql.functions import current_timestamp,lit



def run_bronze_stores(spark):

    stores_df = (
        spark.read
        .jdbc(
            url=MYSQL_JDBC_URL,
            table="stores",
            properties=MYSQL_CONNECTION_PROPERTIES
        )
    )

    bronze_stores_df = (
        stores_df
        .withColumn(
            "ingestion_timestamp",
            current_timestamp()
        )
        .withColumn(
            "source_system",
            lit("retail_oltp")
        )
    )

    bronze_stores_df.show()

    bronze_stores_df.write.mode("overwrite")\
                    .parquet("data/bronze/stores")



    print("bronze stores layes ingested")



if __name__ == "__main__":

    spark = create_spark_session("Bronze stores ingestion")

    print("spark started")

    run_bronze_stores(spark)

    spark.stop()

