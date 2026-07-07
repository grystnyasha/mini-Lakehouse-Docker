-- Replace <SNAPSHOT_ID> with the value returned by:
-- SELECT snapshot_id FROM iceberg.demo."orders$snapshots" ORDER BY committed_at DESC LIMIT 1;
SELECT *
FROM iceberg.demo.orders FOR VERSION AS OF <SNAPSHOT_ID>
ORDER BY order_id;
