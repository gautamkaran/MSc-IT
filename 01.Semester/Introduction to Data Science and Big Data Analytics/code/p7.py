# Part B :- To write and execute a simple PySpark program to count words.
from pyspark.sql import SparkSession

# Create Spark Session
spark = (
    SparkSession.builder
    .master("local[*]")
    .appName("WordCount")
    .getOrCreate()
)

# Sample Data
data = ["Hello World", "Hello Spark", "Spark is Easy"]

# Create RDD
rdd = spark.sparkContext.parallelize(data)

# Word Count
words = rdd.flatMap(lambda x: x.split())
counts = words.map(lambda x: (x, 1)).reduceByKey(lambda a, b: a + b)

# Display Output
for word, count in sorted(counts.collect()):
    print(word, ":", count)

spark.stop()