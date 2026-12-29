SELECT
    MIN(date) AS first_date,
    MAX(date) AS last_date
FROM stock_market_with_metrics;

SELECT
    SUM(volume) AS total_trading_volume
FROM stock_market_with_metrics;

SELECT
    MAX(`close`) AS highest_closing_price
FROM stock_market_with_metrics;

SELECT
    MIN(`close`) AS lowest_closing_price
FROM stock_market_with_metrics;

SELECT
    COUNT(DISTINCT symbol) AS total_unique_stocks
FROM stock_market_with_metrics;


SELECT DISTINCT symbol
FROM stock_market_with_metrics
ORDER BY symbol;


SELECT
    MAX(`close`) AS highest_closing_price
FROM stock_market_with_metrics
WHERE symbol = 'ADANIPORTS';


SELECT
    MIN(`close`) AS lowest_closing_price
FROM stock_market_with_metrics
WHERE symbol = 'ADANIPORTS';


SELECT
    AVG(`close`) AS average_closing_price
FROM stock_market_with_metrics
WHERE symbol = 'ADANIPORTS';



SELECT
    MAX(volume) AS highest_trading_volume
FROM stock_market_with_metrics
WHERE symbol = 'ADANIPORTS';


SELECT
    date,
    symbol,
    volume
FROM stock_market_with_metrics
WHERE symbol = 'ADANIPORTS'
ORDER BY volume DESC
LIMIT 1;


SELECT
    ROUND(AVG(volume), 2) AS average_trading_volume
FROM stock_market_with_metrics
WHERE symbol = 'ADANIPORTS';



SELECT
    ROUND(AVG(`Daily return`), 2) AS average_daily_return
FROM stock_market_with_metrics
WHERE symbol = 'ADANIPORTS';



USE stock_market_analysis;

SELECT *
FROM stock_market_with_metrics
LIMIT 5;






SELECT Daily_Return
FROM stock_market_with_metrics
WHERE Symbol = 'ADANIPORTS'
LIMIT 5;




SELECT
    ROUND(AVG(CAST(Daily_Return AS DECIMAL(10,4))), 2) AS Average_Daily_Return
FROM stock_market_with_metrics
WHERE Symbol = 'ADANIPORTS';


SELECT
    MAX(CAST(NULLIF(Daily_Return, '') AS DECIMAL(10,4)))
    AS Highest_Daily_Return
FROM stock_market_with_metrics
WHERE Symbol = 'ADANIPORTS';


SELECT
    MIN(CAST(NULLIF(Daily_Return, '') AS DECIMAL(10,4)))
    AS Lowest_Daily_Return
FROM stock_market_with_metrics
WHERE Symbol = 'ADANIPORTS';

SELECT
    Date,
    Symbol,
    Daily_Return
FROM stock_market_with_metrics
WHERE Symbol = 'ADANIPORTS'
ORDER BY CAST(Daily_Return AS DECIMAL(10,4)) DESC
LIMIT 1;


SELECT
    Date,
    Symbol,
    Daily_Return
FROM stock_market_with_metrics
WHERE Symbol = 'ADANIPORTS'
ORDER BY CAST(Daily_Return AS DECIMAL(10,4)) ASC
LIMIT 1;



SELECT
    YEAR(STR_TO_DATE(Date, '%Y-%m-%d')) AS Year,
    ROUND(AVG(Close), 2) AS Average_Closing_Price
FROM stock_market_with_metrics
WHERE Symbol = 'ADANIPORTS'
GROUP BY YEAR(STR_TO_DATE(Date, '%Y-%m-%d'))
ORDER BY Year;


SELECT
    YEAR(STR_TO_DATE(Date, '%Y-%m-%d')) AS Year,
    SUM(Volume) AS Total_Trading_Volume
FROM stock_market_with_metrics
WHERE Symbol = 'ADANIPORTS'
GROUP BY YEAR(STR_TO_DATE(Date, '%Y-%m-%d'))
ORDER BY Year;


SELECT
    YEAR(STR_TO_DATE(Date, '%Y-%m-%d')) AS Year,
    ROUND(
        AVG(CAST(NULLIF(Daily_Return, '') AS DECIMAL(10,4))),
        2
    ) AS Average_Daily_Return
FROM stock_market_with_metrics
WHERE Symbol = 'ADANIPORTS'
GROUP BY YEAR(STR_TO_DATE(Date, '%Y-%m-%d'))
ORDER BY Year;



SELECT
    YEAR(STR_TO_DATE(Date, '%Y-%m-%d')) AS Year,
    MAX(Close) AS Highest_Closing_Price
FROM stock_market_with_metrics
WHERE Symbol = 'ADANIPORTS'
GROUP BY YEAR(STR_TO_DATE(Date, '%Y-%m-%d'))
ORDER BY Year;

SELECT
    YEAR(STR_TO_DATE(Date, '%Y-%m-%d')) AS Year,
    MIN(Close) AS Lowest_Closing_Price
FROM stock_market_with_metrics
WHERE Symbol = 'ADANIPORTS'
GROUP BY YEAR(STR_TO_DATE(Date, '%Y-%m-%d'))
ORDER BY Year;


SELECT
    YearMonth,
    ROUND(AVG(Close), 2) AS Average_Closing_Price
FROM stock_market_with_metrics
WHERE Symbol = 'ADANIPORTS'
GROUP BY YearMonth
ORDER BY YearMonth;

SELECT
    YearMonth,
    SUM(Volume) AS Total_Monthly_Volume
FROM stock_market_with_metrics
WHERE Symbol = 'ADANIPORTS'
GROUP BY YearMonth
ORDER BY YearMonth;


SELECT
    Date,
    Close,
    CAST(NULLIF(MA_20, '') AS DECIMAL(10,2)) AS MA_20,
    CAST(NULLIF(MA_50, '') AS DECIMAL(10,2)) AS MA_50
FROM stock_market_with_metrics
WHERE Symbol = 'ADANIPORTS'
ORDER BY STR_TO_DATE(Date, '%Y-%m-%d')
LIMIT 20;

SELECT
    COUNT(*) AS Total_Records,
    COUNT(NULLIF(MA_20, '')) AS MA_20_Records,
    COUNT(NULLIF(MA_50, '')) AS MA_50_Records
FROM stock_market_with_metrics
WHERE Symbol = 'ADANIPORTS';


SELECT
    COUNT(*) AS Total_Records,
    SUM(CASE WHEN Close IS NULL THEN 1 ELSE 0 END) AS Missing_Close,
    SUM(CASE WHEN Volume IS NULL THEN 1 ELSE 0 END) AS Missing_Volume,
    SUM(CASE WHEN Symbol IS NULL OR Symbol = '' THEN 1 ELSE 0 END) AS Missing_Symbol
FROM stock_market_with_metrics;


