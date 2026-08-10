from utils.spark_utils import create_spark_session
from config.config import MYSQL_JDBC_URL, MYSQL_CONNECTION_PROPERTIES
from pyspark.sql.functions import current_timestamp,lit


def run_bronze_sales(spark):

    sales_transactions_df = (
        spark.read
        .jdbc(
            url=MYSQL_JDBC_URL,
            table="sales_transactions",
            properties=MYSQL_CONNECTION_PROPERTIES
        )
    )

    bronze_sales_transactions_df = (
        sales_transactions_df
        .withColumn(
            "ingestion_timestamp",
            current_timestamp()
        )
        .withColumn(
            "source_system",
            lit("retail_oltp")
        )
    )

    bronze_sales_transactions_df.show()
    

    bronze_sales_transactions_df.write.mode("overwrite")\
                    .parquet("data/bronze/sales_transactions")

    print(" Bronze layer sales ingested")


if __name__ == "__main__":

    spark = create_spark_session("Bronze sales Ingestion")

    print("spark created")

    run_bronze_sales(spark)

    spark.stop()

