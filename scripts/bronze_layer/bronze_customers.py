from utils.spark_utils import create_spark_session
from config.config import MYSQL_JDBC_URL, MYSQL_CONNECTION_PROPERTIES
from pyspark.sql.functions import current_timestamp,lit





def run_bronze_customers(spark):

    customers_df = (    
        spark.read
        .jdbc(
            url=MYSQL_JDBC_URL,
            properties=MYSQL_CONNECTION_PROPERTIES,
            table="customers"
        )
    )


    customers_df.show()

    customers_df.printSchema()


    bronze_df = (
        customers_df
        .withColumn(
            "ingestion_timestamp",
            current_timestamp()
        )
        .withColumn(
            "source_system",
            lit("retail_oltp")
        )
    )


    bronze_df.write \
        .mode("overwrite") \
        .parquet(
            "data/bronze/customers"
        )


    print("Bronze customer ingestion completed")




if __name__ == "__main__":

    spark = create_spark_session("Bronze customer ingestion")

    print("spark started")

    run_bronze_customers(spark)

    spark.stop()

    