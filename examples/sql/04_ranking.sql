CREATE OR REPLACE TEMP VIEW provider_scores AS
SELECT * FROM VALUES (101,100),(102,100),(103,90),(104,80)
AS s(provider_id,score);

SELECT provider_id,score,
 ROW_NUMBER() OVER(ORDER BY score DESC) AS row_number,
 RANK() OVER(ORDER BY score DESC) AS rank_value,
 DENSE_RANK() OVER(ORDER BY score DESC) AS dense_rank_value
FROM provider_scores;
