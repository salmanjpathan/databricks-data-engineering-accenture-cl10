# Structured Streaming

[Back to roadmap](../README.md)

## 13. Structured Streaming and Kafka [P1]

### 13.1 Structured Streaming
- [ ] Streaming DataFrame basics
- [ ] Source, transformation, and sink
- [ ] Micro-batch execution
- [ ] Trigger types and processing-time trigger
- [ ] Output modes: append, update, complete (where supported)
- [ ] Checkpointing
- [ ] Streaming query lifecycle
- [ ] `foreachBatch`
- [ ] Stream-static join
- [ ] Stream-stream join
- [ ] Stateful vs stateless transformations

### 13.2 Event-time processing
- [ ] Event time vs processing time
- [ ] Watermarks
- [ ] Late-arriving events
- [ ] Windowed aggregations
- [ ] Stateful deduplication
- [ ] State-store growth and cleanup
- [ ] Handling out-of-order data

### 13.3 Kafka / Event Hubs
- [ ] Topic, partition, offset, broker
- [ ] Producer and consumer
- [ ] Consumer groups
- [ ] Partition key and ordering
- [ ] Offset management
- [ ] Consumer lag
- [ ] Parallelism and partition count
- [ ] Schema compatibility concepts
- [ ] Replay and retention
- [ ] Dead-letter/quarantine pattern

### 13.4 Streaming reliability scenarios
- [ ] Query restart and checkpoint recovery
- [ ] Checkpoint path must be unique to a query
- [ ] Duplicate writes to downstream Delta tables
- [ ] Kafka lag increases
- [ ] Processing rate falls below input rate
- [ ] State store grows too large
- [ ] Schema changes break parsing
- [ ] Replay after code or logic correction
- [ ] Exactly-once source/sink guarantees vs end-to-end business idempotency

---
