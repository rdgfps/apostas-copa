import psycopg2


def conectar():
    return psycopg2.connect(
        host="ep-tiny-violet-aiyglas0-pooler.c-4.us-east-1.aws.neon.tech",
        dbname="neondb",
        user="neondb_owner",
        password="npg_L8vqPp9ujxKi",
        port="5432",
        sslmode="require"
    )
