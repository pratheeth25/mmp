SELECT COUNT(DISTINCT "Campaign_ID") AS total_campaigns 
FROM marketing_campaigns;

SELECT SUM("Clicks") AS total_clicks 
FROM marketing_campaigns;

SELECT SUM("Impressions") AS total_impressions 
FROM marketing_campaigns;

SELECT AVG("ROI") AS average_roi 
FROM marketing_campaigns;

SELECT AVG("Conversion_Rate") AS average_conversion_rate 
FROM marketing_campaigns;

SELECT "Campaign_ID", "Company", "ROI" 
FROM marketing_campaigns 
ORDER BY "ROI" DESC 
LIMIT 1;

SELECT "Campaign_ID", "Company", "ROI" 
FROM marketing_campaigns 
ORDER BY "ROI" ASC 
LIMIT 1;

SELECT "Company", SUM("Clicks") AS total_clicks 
FROM marketing_campaigns 
GROUP BY "Company" 
ORDER BY total_clicks DESC 
LIMIT 1;

SELECT "Channel_Used", AVG("ROI") AS avg_roi 
FROM marketing_campaigns 
GROUP BY "Channel_Used" 
ORDER BY avg_roi DESC 
LIMIT 1;

SELECT "Customer_Segment", AVG("Engagement_Score") AS avg_engagement 
FROM marketing_campaigns 
GROUP BY "Customer_Segment";

SELECT "Campaign_Type", AVG("ROI") AS avg_roi 
FROM marketing_campaigns 
GROUP BY "Campaign_Type";

SELECT DATE_TRUNC('month', "Date") AS campaign_month, SUM("Clicks") AS total_clicks, SUM("Conversions") AS total_conversions
FROM marketing_campaigns 
GROUP BY campaign_month
ORDER BY campaign_month;

SELECT "Company", SUM("Acquisition_Cost") AS total_cost 
FROM marketing_campaigns 
GROUP BY "Company" 
ORDER BY total_cost DESC;

SELECT "Campaign_ID", "Company", "Conversions" 
FROM marketing_campaigns 
ORDER BY "Conversions" DESC 
LIMIT 10;

SELECT "Location", AVG("ROI") AS avg_roi, SUM("Conversions") AS total_conversions 
FROM marketing_campaigns 
GROUP BY "Location" 
ORDER BY avg_roi DESC;
