from pyspark.sql import SparkSession, functions as F

spark = SparkSession.builder.appName("day7").master("local[*]").getOrCreate()

customers = spark.createDataFrame(
	[(1,"Asha","Berlin"), (2,"Ben","Munich"), (3,"Chen","Berlin"), (4,"Dana","Hamburg")],
    ["customer_id","name","city"])

orders = spark.createDataFrame([(101,1,50,"paid"), (102,1,70,"paid"), (103,2,20,"cancelled"),
     (104,3,200,"paid"), (105,2,90,"paid"), (106,None,40,"paid")],
    "order_id int, customer_id int, amount int, status string")


paid = orders.filter(F.col("status") == "paid")

big = paid.withColumn("big", F.col("amount") > 60)

big.show()

big.explain()

