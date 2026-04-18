import databases
import sqlalchemy
from config import config

metadata = sqlalchemy.MetaData()

engine = sqlalchemy.create_engine(config.DATABASE_URL, connect_args={"check_same_thread": False})



database = databases.Database(config.DATABASE_URL, force_rollback=config.DB_FORCE_ROLL_BACK)

article_table = sqlalchemy.Table("articles", metadata, sqlalchemy.Column("id", sqlalchemy.Integer, primary_key=True), sqlalchemy.Column("body", sqlalchemy.String), sqlalchemy.Column("user_id", sqlalchemy.ForeignKey("users.id"), nullable=False))

comment_table=sqlalchemy.Table("comments", metadata, sqlalchemy.Column("id", sqlalchemy.Integer, primary_key=True), sqlalchemy.Column("body", sqlalchemy.String), sqlalchemy.Column("article_id", sqlalchemy.ForeignKey("articles.id"), nullable=False), sqlalchemy.Column("user_id", sqlalchemy.ForeignKey("users.id"), nullable=False))

user_table=sqlalchemy.Table("users", metadata, sqlalchemy.Column("id", sqlalchemy.Integer, primary_key=True), sqlalchemy.Column("email", sqlalchemy.String, unique=True), sqlalchemy.Column("password", sqlalchemy.String))

metadata.create_all(engine)