# neural-networks

[标准库分类](../index.md) · [模块索引](../modules.md) · [符号索引](../symbols.md)

本页按源码模块组织已标注接口；未标注部分不在此列表中。

| 模块 | 接口 |
| --- | --- |
| [neural-networks/adamw.el](../modules/neural-networks/adamw.md) | [AdamW](../modules/neural-networks/adamw.md#api-72ebca138f336dfe1a20)、[AdamW.update](../modules/neural-networks/adamw.md#api-221135265f4603f4a498) |
| [neural-networks/autograd.el](../modules/neural-networks/autograd.md) | [Autograd](../modules/neural-networks/autograd.md#api-fe9b9dee2c2f03ef38d0)、[Autograd.square](../modules/neural-networks/autograd.md#api-c7cdb29630ea7e9ca4c3)、[Autograd.sum](../modules/neural-networks/autograd.md#api-4c5a860a89bb4e088fe1)、[Autograd.mean](../modules/neural-networks/autograd.md#api-31175d2b66a5ce9e4d5f)、[Autograd.variable](../modules/neural-networks/autograd.md#api-ab3276f9117e60133442)、[Autograd.valueAndGrad](../modules/neural-networks/autograd.md#api-2c37c8b473d37f9243b7) |
| [neural-networks/data/images.el](../modules/neural-networks/data/images.md) | 模块说明 |
| [neural-networks/data/index.el](../modules/neural-networks/data/index.md) | [Dataset](../modules/neural-networks/data/index.md#api-3357d451b8096d9150b6)、[Sampler](../modules/neural-networks/data/index.md#api-4b5c3036774cf3474e52)、[Sampler.remainingHint](../modules/neural-networks/data/index.md#api-dcd92b87b2eed0591ae0)、[DataLoader](../modules/neural-networks/data/index.md#api-e8831068236aaaf353d3)、[DataLoader.hasNext](../modules/neural-networks/data/index.md#api-58e98b45921aef94fd81)、[DataLoader.remainingHint](../modules/neural-networks/data/index.md#api-dc9875766697337a8ce3)、[DataLoader.save](../modules/neural-networks/data/index.md#api-e9c87836c8629fb1669a)、[DataLoader.restore](../modules/neural-networks/data/index.md#api-45d2fb6c47561221639f)、[DataLoader.next~collate](../modules/neural-networks/data/index.md#api-d4dc9ac658fe6e9c968a)、[DataLoader.next~samples](../modules/neural-networks/data/index.md#api-4232412f3e2beb1e4a64) |
| [neural-networks/data/iterable.el](../modules/neural-networks/data/iterable.md) | [IterableDataLoader](../modules/neural-networks/data/iterable.md#api-213ab192b8e4f1bad5f1) |
| [neural-networks/data/pipeline.el](../modules/neural-networks/data/pipeline.md) | [ThreadSafeDataAccess](../modules/neural-networks/data/pipeline.md#api-b6212dc214c4282806ec)、[StreamDataset](../modules/neural-networks/data/pipeline.md#api-d6f5a5c59147d2b04190)、[ParallelDataLoader](../modules/neural-networks/data/pipeline.md#api-1b577d4c92db601e8bbc) |
| [neural-networks/data/video.el](../modules/neural-networks/data/video.md) | 模块说明 |
| [neural-networks/functional.el](../modules/neural-networks/functional.md) | [crossEntropy](../modules/neural-networks/functional.md#api-6cc740068d672b42626f)、[oneHot](../modules/neural-networks/functional.md#api-956d05922bbc9c543e7d) |
| [neural-networks/graph/errors.el](../modules/neural-networks/graph/errors.md) | 模块说明 |
| [neural-networks/index.el](../modules/neural-networks/index.md) | 模块说明 |
| [neural-networks/losses/index.el](../modules/neural-networks/losses/index.md) | [maeLoss](../modules/neural-networks/losses/index.md#api-cc55a668339edc941395)、[huberLoss](../modules/neural-networks/losses/index.md#api-86753a5a07c600430493) |
| [neural-networks/losses/reduction.el](../modules/neural-networks/losses/reduction.md) | [reduceLoss](../modules/neural-networks/losses/reduction.md#api-071d1875e8a548a9528d) |
| [neural-networks/model.el](../modules/neural-networks/model.md) | [Linear](../modules/neural-networks/model.md#api-f9616a28e08030b55cfb)、[ReLU](../modules/neural-networks/model.md#api-f46f2b7a970cd6420534)、[Sequential](../modules/neural-networks/model.md#api-3de3a8b723127e06dd74)、[Sequential.forward](../modules/neural-networks/model.md#api-daa36f8828e242c94dc1)、[Sequential.valueAndGrad](../modules/neural-networks/model.md#api-b110e0a242d250ad6166) |
| [neural-networks/optimizer.el](../modules/neural-networks/optimizer.md) | [SGD](../modules/neural-networks/optimizer.md#api-6d3c31621381d78a2d47)、[SGD.update](../modules/neural-networks/optimizer.md#api-fda9885666e0c1fb1e9b) |
| [neural-networks/precision/index.el](../modules/neural-networks/precision/index.md) | [PrecisionPolicy](../modules/neural-networks/precision/index.md#api-d5d4cbd0046b25f173e7)、[GradScaler](../modules/neural-networks/precision/index.md#api-a45c1b7b44c416e084fb)、[MixedPrecision](../modules/neural-networks/precision/index.md#api-6111898949d7e17475cd)、[bindMixedPrecision](../modules/neural-networks/precision/index.md#api-1c76a57479af3ed008f2) |
| [neural-networks/text/adaptive-codec.el](../modules/neural-networks/text/adaptive-codec.md) | 模块说明 |
| [neural-networks/text/adaptive-model.el](../modules/neural-networks/text/adaptive-model.md) | 模块说明 |
| [neural-networks/text/adaptive-profile.el](../modules/neural-networks/text/adaptive-profile.md) | [AdaptiveRadixProfile](../modules/neural-networks/text/adaptive-profile.md#api-d64c5887138f0f2b9bb5) |
| [neural-networks/text/config.el](../modules/neural-networks/text/config.md) | [DecoderConfig](../modules/neural-networks/text/config.md#api-421a6ec1d0a5c1f04046) |
| [neural-networks/text/data.el](../modules/neural-networks/text/data.md) | [LanguageModelWindows](../modules/neural-networks/text/data.md#api-0a1a45f6971031715620) |
| [neural-networks/text/decoder.el](../modules/neural-networks/text/decoder.md) | [CausalLanguageModel](../modules/neural-networks/text/decoder.md#api-f1bfef9fe7b41a7e212c) |
| [neural-networks/text/elm-archive.el](../modules/neural-networks/text/elm-archive.md) | 模块说明 |
| [neural-networks/text/elm-golden.el](../modules/neural-networks/text/elm-golden.md) | 模块说明 |
| [neural-networks/text/elm-predictor.el](../modules/neural-networks/text/elm-predictor.md) | [elmZeroParameters](../modules/neural-networks/text/elm-predictor.md#api-f24740525f0c14166f20) |
| [neural-networks/text/elm-release.el](../modules/neural-networks/text/elm-release.md) | 模块说明 |
| [neural-networks/text/elm-source.el](../modules/neural-networks/text/elm-source.md) | 模块说明 |
| [neural-networks/text/elm-stream-backbone.el](../modules/neural-networks/text/elm-stream-backbone.md) | 模块说明 |
| [neural-networks/text/elm-stream-copy.el](../modules/neural-networks/text/elm-stream-copy.md) | 模块说明 |
| [neural-networks/text/elm-stream-frame.el](../modules/neural-networks/text/elm-stream-frame.md) | 模块说明 |
| [neural-networks/text/elm-stream-readout.el](../modules/neural-networks/text/elm-stream-readout.md) | 模块说明 |
| [neural-networks/text/elm-stream-vocabulary.el](../modules/neural-networks/text/elm-stream-vocabulary.md) | 模块说明 |
| [neural-networks/text/elm-training.el](../modules/neural-networks/text/elm-training.md) | [ElmTrainingOptions](../modules/neural-networks/text/elm-training.md#api-a1442d0c0bb18ab48cf3)、[elmEvaluate](../modules/neural-networks/text/elm-training.md#api-a9e1f3d5ec48e670605d)、[elmRankModels](../modules/neural-networks/text/elm-training.md#api-15f3f84092ae78571b4b)、[elmInitialize](../modules/neural-networks/text/elm-training.md#api-09c04b7152455a6dc29c)、[elmTrain](../modules/neural-networks/text/elm-training.md#api-c6e3a30cf8a119cbbe36)、[elmTrainStages](../modules/neural-networks/text/elm-training.md#api-86b0bd655e337c135d54) |
| [neural-networks/text/elm-vocabulary.el](../modules/neural-networks/text/elm-vocabulary.md) | [elmRefreshVocabulary](../modules/neural-networks/text/elm-vocabulary.md#api-cd27be913de212021c28) |
| [neural-networks/text/generation.el](../modules/neural-networks/text/generation.md) | [GenerationOptions](../modules/neural-networks/text/generation.md#api-2303e0907642e9bc866e) |
| [neural-networks/text/index.el](../modules/neural-networks/text/index.md) | [generateText](../modules/neural-networks/text/index.md#api-4cef645bf57c84498b12) |
| [neural-networks/text/package.el](../modules/neural-networks/text/package.md) | [LanguageModelPackage](../modules/neural-networks/text/package.md#api-a8856762f284ccee6452) |
| [neural-networks/text/tokenizer.el](../modules/neural-networks/text/tokenizer.md) | [trainBytePairTokenizer](../modules/neural-networks/text/tokenizer.md#api-408a7f0e6aa9d7ecfdf8) |
