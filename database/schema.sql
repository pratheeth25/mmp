CREATE TABLE IF NOT EXISTS marketing_campaigns (
    Campaign_ID     VARCHAR(50) PRIMARY KEY,
    Company         VARCHAR(255) NOT NULL,
    Campaign_Type   VARCHAR(100) NOT NULL,
    Target_Audience VARCHAR(100),
    Duration        INTEGER CHECK (Duration > 0),
    Channel_Used    VARCHAR(100) NOT NULL,
    Conversion_Rate FLOAT CHECK (Conversion_Rate >= 0 AND Conversion_Rate <= 1),
    Acquisition_Cost FLOAT CHECK (Acquisition_Cost >= 0),
    ROI             FLOAT,
    Location        VARCHAR(100),
    Language        VARCHAR(50),
    Clicks          INTEGER CHECK (Clicks >= 0),
    Impressions     INTEGER CHECK (Impressions >= 0),
    Engagement_Score FLOAT,
    Customer_Segment VARCHAR(100),
    Date            DATE NOT NULL,
    Conversions     INTEGER CHECK (Conversions >= 0)
);

CREATE INDEX IF NOT EXISTS idx_campaigns_date ON marketing_campaigns (Date);
CREATE INDEX IF NOT EXISTS idx_campaigns_company ON marketing_campaigns (Company);
CREATE INDEX IF NOT EXISTS idx_campaigns_channel ON marketing_campaigns (Channel_Used);
