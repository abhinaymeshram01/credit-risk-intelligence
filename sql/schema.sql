CREATE TABLE IF NOT EXISTS credit_customers (
    customer_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    limit_bal NUMERIC(15, 2) NOT NULL,
    sex INTEGER,
    education INTEGER,
    marriage INTEGER,
    age INTEGER,

    pay_0 INTEGER,
    pay_2 INTEGER,
    pay_3 INTEGER,
    pay_4 INTEGER,
    pay_5 INTEGER,
    pay_6 INTEGER,

    bill_amt1 NUMERIC(15, 2),
    bill_amt2 NUMERIC(15, 2),
    bill_amt3 NUMERIC(15, 2),
    bill_amt4 NUMERIC(15, 2),
    bill_amt5 NUMERIC(15, 2),
    bill_amt6 NUMERIC(15, 2),

    pay_amt1 NUMERIC(15, 2),
    pay_amt2 NUMERIC(15, 2),
    pay_amt3 NUMERIC(15, 2),
    pay_amt4 NUMERIC(15, 2),
    pay_amt5 NUMERIC(15, 2),
    pay_amt6 NUMERIC(15, 2),

    default_next_month INTEGER NOT NULL
        CHECK (default_next_month IN (0, 1)),

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);