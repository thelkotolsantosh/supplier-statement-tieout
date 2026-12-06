CREATE TABLE item (
    source TEXT NOT NULL CHECK(source IN ('statement','ledger')),
    supplier TEXT NOT NULL,
    currency TEXT NOT NULL,
    document TEXT NOT NULL,
    balance INTEGER NOT NULL,
    PRIMARY KEY(source,supplier,currency,document)
);
