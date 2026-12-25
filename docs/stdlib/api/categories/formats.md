# formats

[标准库分类](../index.md) · [模块索引](../modules.md) · [符号索引](../symbols.md)

本页按源码模块组织已标注接口；未标注部分不在此列表中。

| 模块 | 接口 |
| --- | --- |
| [formats/binary/bytes.el](../modules/formats/binary/bytes.md) | 模块说明 |
| [formats/binary/crc32.el](../modules/formats/binary/crc32.md) | 模块说明 |
| [formats/binary/deflate.el](../modules/formats/binary/deflate.md) | 模块说明 |
| [formats/binary/integers.el](../modules/formats/binary/integers.md) | [append_u32le](../modules/formats/binary/integers.md#api-adf221603112d0b72673)、[read_u32le](../modules/formats/binary/integers.md#api-b2174b551adaf7dc2ee2) |
| [formats/binary/packed-fields.el](../modules/formats/binary/packed-fields.md) | 模块说明 |
| [formats/catalog.el](../modules/formats/catalog.md) | [Formats.Text](../modules/formats/catalog.md#api-426f29b608524232d1d5)、[Formats.JSON](../modules/formats/catalog.md#api-8c6a74f0dcca022a47fe)、[Formats.YAML](../modules/formats/catalog.md#api-fbf92ae2683761a0bdfd)、[Formats.TOML](../modules/formats/catalog.md#api-240e3be06bf30f869deb)、[Formats.XML](../modules/formats/catalog.md#api-16c927493243aabde36f)、[Formats.CSV](../modules/formats/catalog.md#api-b577f657350bd8920ef1)、[Formats.TSV](../modules/formats/catalog.md#api-a368a8e76619448572b9)、[Formats.INI](../modules/formats/catalog.md#api-55d67e200d0125b39d56)、[Formats.Form](../modules/formats/catalog.md#api-266ca4be1f845b2932f7)、[Formats.EOL](../modules/formats/catalog.md#api-9fe555883af8dd171bdf)、[Formats.EOD](../modules/formats/catalog.md#api-3d30528a276ce4d8b0b0)、[formats](../modules/formats/catalog.md#api-74c1cd6dfd7b87078df0) |
| [formats/delimited-text/diagnostics.el](../modules/formats/delimited-text/diagnostics.md) | 模块说明 |
| [formats/delimited-text/format.el](../modules/formats/delimited-text/format.md) | [CSVFormat](../modules/formats/delimited-text/format.md#api-fcc8124032d5496325a9)、[TSVFormat](../modules/formats/delimited-text/format.md#api-eaa4e553dca5784db543)、[DelimitedFormat](../modules/formats/delimited-text/format.md#api-9b522fe45816c842dd56) |
| [formats/delimited-text/index.el](../modules/formats/delimited-text/index.md) | 模块说明 |
| [formats/delimited-text/records.el](../modules/formats/delimited-text/records.md) | [DelimitedColumn](../modules/formats/delimited-text/records.md#api-ae65a25c22678ca8826f)、[csvRecords](../modules/formats/delimited-text/records.md#api-1b3fa16b92e13c9751fd)、[tsvRecords](../modules/formats/delimited-text/records.md#api-0fa1975089f90d09d885) |
| [formats/delimited-text/row.el](../modules/formats/delimited-text/row.md) | 模块说明 |
| [formats/delimited-text/stream.el](../modules/formats/delimited-text/stream.md) | [CsvErrorKind](../modules/formats/delimited-text/stream.md#api-64eb06a5578696bafd4c)、[CsvReadError](../modules/formats/delimited-text/stream.md#api-17dde26f21ce364800da)、[CsvReadPosition](../modules/formats/delimited-text/stream.md#api-a30a6cdf7c45ab82d57e)、[CsvCancellationReceipt](../modules/formats/delimited-text/stream.md#api-21e5b86ac2b4006217c9)、[CsvRowPosition](../modules/formats/delimited-text/stream.md#api-11620e91f1d04de2ffdd)、[CsvRowBatch](../modules/formats/delimited-text/stream.md#api-1b09d9c5227762bd78c8)、[CsvRowReader](../modules/formats/delimited-text/stream.md#api-d1a32b0db6f02835cc7e)、[CsvRowReader.iterator](../modules/formats/delimited-text/stream.md#api-db09ed850806ae543dd9)、[CsvRowReader.readBatch](../modules/formats/delimited-text/stream.md#api-f1dc0dce1665c32a02e0)、[CsvRowReader.remainingHint](../modules/formats/delimited-text/stream.md#api-6f03d2fb84370efa99ad)、[CsvRowReader.closed](../modules/formats/delimited-text/stream.md#api-52e6001078443cebfb4c)、[CsvRowReader.close](../modules/formats/delimited-text/stream.md#api-9751d6d8787b1235df9c)、[openCSVRows](../modules/formats/delimited-text/stream.md#api-6f7101cca85917c43295)、[CsvRowWriter](../modules/formats/delimited-text/stream.md#api-9b8054b5e1ed2e3655c2)、[CsvRowWriter.writeBatch](../modules/formats/delimited-text/stream.md#api-77a92018392ed62ab0a0)、[CsvRowWriter.close](../modules/formats/delimited-text/stream.md#api-eff325a88b01086ab201)、[openCSVWriter](../modules/formats/delimited-text/stream.md#api-59ba7decf19e9abe0a4d) |
| [formats/document-value.el](../modules/formats/document-value.md) | [DocumentValue](../modules/formats/document-value.md#api-74045a5bdca44d96bfa0) |
| [formats/errors.el](../modules/formats/errors.md) | [FormatWriteError](../modules/formats/errors.md#api-bc657ba23820b56869f5) |
| [formats/index.el](../modules/formats/index.md) | 模块说明 |
| [formats/ini/index.el](../modules/formats/ini/index.md) | 模块说明 |
| [formats/internal/reader.el](../modules/formats/internal/reader.md) | [FormatReader](../modules/formats/internal/reader.md#api-6294acf3e2019c5687f5) |
| [formats/internal/writer.el](../modules/formats/internal/writer.md) | 模块说明 |
| [formats/json/codec.el](../modules/formats/json/codec.md) | 模块说明 |
| [formats/json/index.el](../modules/formats/json/index.md) | [JSONFormat](../modules/formats/json/index.md#api-3c46cb0001693b6cd57f) |
| [formats/json/limits.el](../modules/formats/json/limits.md) | [JsonLimits](../modules/formats/json/limits.md#api-0b8ce6a01434f6c89e99) |
| [formats/json/variants.el](../modules/formats/json/variants.md) | 模块说明 |
| [formats/limits.el](../modules/formats/limits.md) | [FormatLimits](../modules/formats/limits.md#api-58d6273bcca94c6e5df8) |
| [formats/parquet/errors.el](../modules/formats/parquet/errors.md) | 模块说明 |
| [formats/parquet/pages.el](../modules/formats/parquet/pages.md) | [decodeParquetChunk](../modules/formats/parquet/pages.md#api-7a2a75a3bad00a0ea7ca) |
| [formats/radix-record.el](../modules/formats/radix-record.md) | 模块说明 |
| [formats/serialization/digit-file.el](../modules/formats/serialization/digit-file.md) | [encodeEodDigitFile](../modules/formats/serialization/digit-file.md#api-5f1e5511892051aae77e)、[decodeEodDigitFile](../modules/formats/serialization/digit-file.md#api-5e2fe75ef5463fe8c852) |
| [formats/serialization/digit-profile.el](../modules/formats/serialization/digit-profile.md) | [EodDigitProfile](../modules/formats/serialization/digit-profile.md#api-99be3934839f1ead7921)、[targetEodDigitProfile](../modules/formats/serialization/digit-profile.md#api-c80af33e1eb6c69c7d01) |
| [formats/serialization/file-formats.el](../modules/formats/serialization/file-formats.md) | [EodFormat](../modules/formats/serialization/file-formats.md#api-b8d623f45ed4a2fff6dc) |
| [formats/serialization/io.el](../modules/formats/serialization/io.md) | [writeFile](../modules/formats/serialization/io.md#api-dce886b7156dfdf64882)、[readFile](../modules/formats/serialization/io.md#api-3c4981f21f454858a12a)、[printFile](../modules/formats/serialization/io.md#api-69f145632c056e9641a4)、[scanFile](../modules/formats/serialization/io.md#api-26698a25bfd82e6f43b6) |
| [formats/text-format.el](../modules/formats/text-format.md) | [TextFormat](../modules/formats/text-format.md#api-5d821ca4f8d541863abb)、[TextFormat.of](../modules/formats/text-format.md#api-9c21f7d62bdabbb77e1d) |
| [formats/toml/index.el](../modules/formats/toml/index.md) | 模块说明 |
| [formats/typed/fields.el](../modules/formats/typed/fields.md) | [fields](../modules/formats/typed/fields.md#api-12d05f7b066d4b2d55ce) |
| [formats/typed/format.el](../modules/formats/typed/format.md) | [field](../modules/formats/typed/format.md#api-0d0d8821a80007064cbc)、[optional](../modules/formats/typed/format.md#api-b73ce7ed1ae3af79e2aa)、[where](../modules/formats/typed/format.md#api-e9973cf962418edaa31c)、[arrayOf](../modules/formats/typed/format.md#api-cac7e92aa0fda9954537)、[BoundFormat.into](../modules/formats/typed/format.md#api-3a79192ed4507a8e5b78) |
| [formats/value-io.el](../modules/formats/value-io.md) | [validateAndParseAs](../modules/formats/value-io.md#api-cf413d2c1ed35d48725a)、[validateAs](../modules/formats/value-io.md#api-9b06b3ecbf0055c47ef0)、[parseAs](../modules/formats/value-io.md#api-ea08b9e7893fb3fb521d)、[serializeAs](../modules/formats/value-io.md#api-f5c7b4e7bf5e8f2e2a57) |
| [formats/xml/binding.el](../modules/formats/xml/binding.md) | [XmlSource](../modules/formats/xml/binding.md#api-a15fcf6e047176def3ea)、[XmlMember](../modules/formats/xml/binding.md#api-0c084a2964928683f756) |
| [formats/xml/events.el](../modules/formats/xml/events.md) | [XmlEventReader](../modules/formats/xml/events.md#api-9da77276f6b6713cc845)、[XmlEventReader.remainingHint](../modules/formats/xml/events.md#api-b601cd87a029d2475c68) |
| [formats/xml/index.el](../modules/formats/xml/index.md) | [xmlRecord](../modules/formats/xml/index.md#api-2073e4d18418138e3e48) |
| [formats/yaml/index.el](../modules/formats/yaml/index.md) | 模块说明 |
| [formats/yaml/writer.el](../modules/formats/yaml/writer.md) | 模块说明 |
