from pyspark.sql import SparkSession
import os
import sys


def create_spark_session(app_name):

# PySpark uses the same Python environment
    os.environ["PYSPARK_PYTHON"] = sys.executable
    os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable

# Hadoop configuration for Windows
    os.environ["HADOOP_HOME"] = "C:\\hadoop"
    os.environ["hadoop.home.dir"] = "C:\\hadoop"

    spark = (
        SparkSession.builder
        .appName(app_name)
        .master("local[*]")
        .config(
            "spark.jars",
            "jars/mysql-connector-j-9.7.0.jar"
        )
        .getOrCreate()
    )

    return spark