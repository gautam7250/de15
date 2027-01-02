from pathlib import Path
from pyspark.sql import SparkSession, functions as F

here = Path(__file__).parent                     # this script's folder
spark = SparkSession.builder.master("local[*]").getOrCreate()

# sample raw file: one duplicate and one bad amount
(here / "sales.csv").write_text(
    "order_id,city,amount,order_date\n"
    "1,Berlin,50,2026-12-01\n"
    "2,Munich,70,2026-12-01\n"
    "2,Munich,70,2026-12-01\n"
    "3,Berlin,abc,2026-12-02\n"
    "4,Berlin,30,2026-12-02\n")

raw = spark.read.csv(str(here / "sales.csv"), header=True)       # extract
typed = raw.withColumn("amount", F.expr("try_cast(amount as int)"))  # bad text -> NULL
bad = typed.filter(F.col("amount").isNull())                     # rejected rows
clean = typed.filter(F.col("amount").isNotNull()).dropDuplicates(["order_id"])

clean.write.mode("overwrite").partitionBy("order_date").parquet(str(here / "output"))  # load
summary = clean.groupBy("city").agg(F.sum("amount").alias("total")).orderBy("city")
summary.show()
print("raw:", raw.count(), "clean:", clean.count(), "bad:", bad.count())
spark.stop()

