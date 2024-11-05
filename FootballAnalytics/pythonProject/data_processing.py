"""
data_processing.py
This script processes the data fetched from the API.
Author: [Daniella Quinn]
Date: [01/11/2024]
"""

from pyspark.sql import SparkSession
from pyspark.sql.types import StructType, StructField, StringType, IntegerType, ArrayType

# Initialise spark session
spark = SparkSession.builder \
    .appName("FootballLiveDataStream") \
    .getOrCreate()

# Define scheme for JSON data
schema = StructType([
    StructField("fixture_id", IntegerType(), True),
    StructField("teams", StructType([
        StructField("home", StringType(), True),
        StructField("away", StringType(), True),
    ])),
    StructField("score", StructType([
        StructField("fulltime", StructType([
            StructField("home", IntegerType(), True),
            StructField("away", IntegerType(), True)
        ])),
    ])),
    StructField("statistics", ArrayType(StructType([
        StructField("type", StringType(), True),
        StructField("value", IntegerType(), True),
        ])))
])