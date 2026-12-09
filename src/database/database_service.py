from src.database.connection import get_database_engine
from src.database.customer_repository import get_all_customers,get_customer_by_id
from src.database.analytics_repository import get_portfolio_metrics,get_default_rate_by_delay, get_default_rate_by_delay_count, get_default_rate_by_utilization
from src.data.ingestion import load_credit_data
from src.database.health import check_database_connection

def initialize_database():
    """
    Initialize the database engine.
    """
    return get_database_engine()

def ingest_dataset(engine):
    """
    Load the cleaned credit dataset into PostgreSQL.
    """
    return load_credit_data(engine)

def fetch_all_customers(engine):
    return get_all_customers(engine)

def fetch_customer(engine, customer_id):
    return get_customer_by_id(engine, customer_id)

def fetch_portfolio_metrics(engine):
    return get_portfolio_metrics(engine)

def fetch_default_rate_by_delay(engine):
    return get_default_rate_by_delay(engine)

def check_database_health(engine):
    return check_database_connection(engine)

def fetch_default_rate_by_delay_count(engine):
    return get_default_rate_by_delay_count(engine)

def fetch_default_rate_by_utilization(engine):
    return get_default_rate_by_utilization(engine)