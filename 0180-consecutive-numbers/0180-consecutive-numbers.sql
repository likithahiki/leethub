SELECT DISTINCT num AS ConsecutiveNums
FROM (
    SELECT
        id,
        num,
        LAG(id, 1) OVER (ORDER BY id) AS prev_id,
        LEAD(id, 1) OVER (ORDER BY id) AS next_id,
        LAG(num, 1) OVER (ORDER BY id) AS prev_num,
        LEAD(num, 1) OVER (ORDER BY id) AS next_num
    FROM Logs
) AS t
WHERE num = prev_num
  AND num = next_num
  AND id = prev_id + 1
  AND next_id = id + 1;
