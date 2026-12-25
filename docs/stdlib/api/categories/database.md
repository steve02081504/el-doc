# database

[标准库分类](../index.md) · [模块索引](../modules.md) · [符号索引](../symbols.md)

本页按源码模块组织已标注接口；未标注部分不在此列表中。

| 模块 | 接口 |
| --- | --- |
| [database/admin/client-write-intent.el](../modules/database/admin/client-write-intent.md) | 模块说明 |
| [database/admin/durable-writes.el](../modules/database/admin/durable-writes.md) | 模块说明 |
| [database/admin/index.el](../modules/database/admin/index.md) | 模块说明 |
| [database/auto/index.el](../modules/database/auto/index.md) | 模块说明 |
| [database/cluster/index.el](../modules/database/cluster/index.md) | 模块说明 |
| [database/column-batch.el](../modules/database/column-batch.md) | [ColumnView](../modules/database/column-batch.md#api-1736e7fb6d2bc73dc0fc)、[ColumnBatch](../modules/database/column-batch.md#api-1bd2ba0b9ff66d8822db) |
| [database/csv-import.el](../modules/database/csv-import.md) | [CsvSource](../modules/database/csv-import.md#api-92d7e6e6edac6abbcc46) |
| [database/engine.el](../modules/database/engine.md) | [EngineOptions](../modules/database/engine.md#api-6a6621c3f7cdee0ffcec)、[CommitReceipt](../modules/database/engine.md#api-44932a21a817f90a9655)、[CommitReceipt.requireCommitted](../modules/database/engine.md#api-6cc2b741a10b8eebbbf0)、[openDatabase](../modules/database/engine.md#api-e5ea93b339773da61f63) |
| [database/errors.el](../modules/database/errors.md) | 模块说明 |
| [database/execution.el](../modules/database/execution.md) | [Execution](../modules/database/execution.md#api-e2ad4bd72f4ec7c53a3a) |
| [database/index.el](../modules/database/index.md) | 模块说明 |
| [database/memory-provider.el](../modules/database/memory-provider.md) | [memoryProvider](../modules/database/memory-provider.md#api-7246c6e9c30331ae57ef) |
| [database/parquet-import.el](../modules/database/parquet-import.md) | [ParquetSource](../modules/database/parquet-import.md#api-00f1f6b40fa7efcac45c) |
| [database/queries/aggregates.el](../modules/database/queries/aggregates.md) | 模块说明 |
| [database/queries/count.el](../modules/database/queries/count.md) | [count](../modules/database/queries/count.md#api-bb36ff1e05f72859f418) |
| [database/queries/incremental.el](../modules/database/queries/incremental.md) | [IncrementalStats](../modules/database/queries/incremental.md#api-b2de52b7b888d96febde)、[IncrementalRuntime](../modules/database/queries/incremental.md#api-1928dedd5b9ade297384)、[IncrementalRuntime.revision](../modules/database/queries/incremental.md#api-dcdd38a2d5cf573cf329)、[IncrementalRuntime.stats](../modules/database/queries/incremental.md#api-ee9c17173826fe195b38)、[IncrementalRuntime.invalidateAll](../modules/database/queries/incremental.md#api-f082586fd21f642bfc83)、[IncrementalRuntime.setInput](../modules/database/queries/incremental.md#api-8d78e9d6a50f66d924ac)、[IncrementalRuntime.hasInput](../modules/database/queries/incremental.md#api-5cb553d8f853de8adc17)、[IncrementalRuntime.readInput](../modules/database/queries/incremental.md#api-0173a48294e1f147a1b0)、[IncrementalRuntime.defineQuery](../modules/database/queries/incremental.md#api-cb21542c0b17eab323d4)、[IncrementalRuntime.query](../modules/database/queries/incremental.md#api-c3497a220d87aa50a52c) |
| [database/queries/index.el](../modules/database/queries/index.md) | [ResultQueryCursor](../modules/database/queries/index.md#api-c18599c657bf80507305)、[ResultQueryCursor.remainingHint](../modules/database/queries/index.md#api-0d4a11fbb0033fdeedb9)、[finiteQuery](../modules/database/queries/index.md#api-b8331a980e8db2386d06) |
| [database/queries/ordering.el](../modules/database/queries/ordering.md) | 模块说明 |
| [database/queries/source-emitter.el](../modules/database/queries/source-emitter.md) | 模块说明 |
| [database/queries/source-syntax.el](../modules/database/queries/source-syntax.md) | [query](../modules/database/queries/source-syntax.md#api-6d2f5f98710034da5303) |
| [database/query.el](../modules/database/query.md) | [QueryCursor](../modules/database/query.md#api-07f5b1c3a189f0534a2d)、[QueryCursor.remainingHint](../modules/database/query.md#api-f57feb44b87938338909)、[scanRelation](../modules/database/query.md#api-1e38a3840bf2801bdeb5) |
| [database/schema.el](../modules/database/schema.md) | [numberType](../modules/database/schema.md#api-168a9f3fe6cac00dba75)、[textType](../modules/database/schema.md#api-01c8b394aea64a8226e6)、[RelationSchema](../modules/database/schema.md#api-57d01fae14e24a88809b)、[Row](../modules/database/schema.md#api-d2ec9e367b039d960c62)、[defineColumn](../modules/database/schema.md#api-2830a663698fd3996750) |
| [database/source-syntax.el](../modules/database/source-syntax.md) | [query](../modules/database/source-syntax.md#api-703451589618b8e34ad1) |
| [database/storage/digit-framing.el](../modules/database/storage/digit-framing.md) | [targetStorageDigitProfile](../modules/database/storage/digit-framing.md#api-a0b3c9cadc98ac106c18) |
| [database/stream.el](../modules/database/stream.md) | [RowStream](../modules/database/stream.md#api-6955d28aebf4e39bc7b1)、[RowStream.remainingHint](../modules/database/stream.md#api-10b98941c95425baddf6)、[arrayStream](../modules/database/stream.md#api-ce00591719b25ff32c7a) |
| [database/table.el](../modules/database/table.md) | [ColumnDefinition](../modules/database/table.md#api-cb75895abca603a8aef6)、[TableDefinition](../modules/database/table.md#api-0323b51e7a63835f6e30) |
| [database/transaction/index.el](../modules/database/transaction/index.md) | 模块说明 |
| [database/typed-aggregate.el](../modules/database/typed-aggregate.md) | 模块说明 |
