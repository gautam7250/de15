from pyspark.sql import SparkSession, functions as F
from pyspark.sql.window import Window

spark = SparkSession.builder.master("local[*]").getOrCreate()

clicks = spark.createDataFrame(
    [(1,"2026-12-01 10:00:00"), (1,"2026-12-01 10:10:00"), (1,"2026-12-01 11:00:00"),
     (2,"2026-12-01 10:05:00"), (2,"2026-12-01 10:20:00")],
    ["user_id","time"]).withColumn("time", F.to_timestamp("time"))  # text -> time

w = Window.partitionBy("user_id").orderBy("time")     # each user, oldest first

result = (clicks
    .withColumn("previous", F.lag("time").over(w))    # previous click time
    .withColumn("gap_min",                            # minutes since then
        (F.unix_timestamp("time") - F.unix_timestamp("previous")) / 60)
    .withColumn("new_session",                        # 1 = a session starts
        F.when(F.col("previous").isNull() | (F.col("gap_min") > 30), 1).otherwise(0))
    .withColumn("session_no", F.sum("new_session").over(w)))  # running total

result.select("user_id", "time", "gap_min", "session_no").orderBy("user_id","time").show()
print("sessions:", result.select("user_id","session_no").distinct().count())
spark.stop()
