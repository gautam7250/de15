from pyspark.sql import SparkSession, functions as F
from pyspark.sql.window import Window

spark = SparkSession.builder.appName("day7").master("local[*]").getOrCreate()  # use all cores

customers = spark.createDataFrame(
    [(1,"Asha","Berlin"), (2,"Ben","Munich"), (3,"Chen","Berlin"), (4,"Dana","Hamburg")],
    ["customer_id","name","city"])
orders = spark.createDataFrame(
    [(101,1,50,"paid"), (102,1,70,"paid"), (103,2,20,"cancelled"),
     (104,3,200,"paid"), (105,2,90,"paid"), (106,None,40,"paid")],
    "order_id int, customer_id int, amount int, status string")

select = customers.select(F.col("name"), F.col("city"))

select.show()

orders_above_60 = orders.filter(F.col("amount") > 60)

orders_above_60.show()


orders.orderBy(F.col("amount").desc()).show()


orders = orders.withColumn(
	"amount_with_tax", F.col("amount") * 1.19)

orders.show()


with_tax = orders.withColumn("amount_with_tax", F.round(F.col("amount") * 1.19, 2))  # new DataFrame
with_tax.show()

renamed = orders.withColumnRenamed("amount", "total")   # another new DataFrame
renamed.show()

orders.filter(F.col("status") == "paid") \
      .agg(F.sum("amount").alias("total_paid")).show()


orders.filter(F.col("status") == "paid").groupBy("customer_id").agg(F.sum("amount").alias("paid_per_customer")).show()


customers.join(orders, customers.customer_id==orders.customer_id, "inner").show()

customers.join(orders, "customer_id", "left_anti").show()



paid_totals = (orders.filter(F.col("status") == "paid")
               .groupBy("customer_id")                     # one group per customer
               .agg(F.sum("amount").alias("total_paid")))  # add their amounts
paid_totals.show()


(customers.join(paid_totals, "customer_id", "left")        # keep every customer
    .withColumn("total_paid",
                F.coalesce(F.col("total_paid"), F.lit(0))) # NULL becomes 0
    .orderBy("customer_id")
    .show())

orders.withColumn("range", F.when(F.col("amount") > 60, "High").otherwise("Low")).show()



w = Window.partitionBy("customer_id").orderBy(F.col("amount").desc())


(orders.filter(F.col("customer_id").isNotNull()).withColumn("rn", F.row_number().over(w)).filter(F.col("rn") == 1).show())


