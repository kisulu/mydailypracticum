import dlt
from dlt.sources.sql_database import sql_database

## CONNECT TO MYSQL
mysql_pipeline = dlt.pipline(
  pipeline_name="mysql_to_postgres",
  destination = "postgres",
  dataset="insurance"
)

source = sql_database(
 credentials ='mysql+pymysql://root:BMW-4578@localhost:3306/insurance',
 schema="insurance"
)

mysql_pipeline.run(source)