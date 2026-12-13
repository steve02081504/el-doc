# cryptography/internal/mldsa-polynomials.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/cryptography.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## ML-DSA-65 的系数、变换与采样 {#api-ca8798999778b225e2db}

源码：`src/stdlib/cryptography/internal/mldsa-polynomials.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/internal/mldsa-polynomials.el#L1)

每个多项式连续存放 256 个系数，矩阵按行展开。变换输出为模 q 的非负代表。
