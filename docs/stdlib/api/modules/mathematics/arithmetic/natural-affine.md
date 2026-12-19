# mathematics/arithmetic/natural-affine.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/mathematics.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 离散自然数算术定律 {#api-4a0bcda0182d6d9f4816}

源码：`src/stdlib/mathematics/arithmetic/natural-affine.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/arithmetic/natural-affine.el#L1)



## nat_arithmetic_rules {#api-6f8677804bdfb5965762}

源码：`src/stdlib/mathematics/arithmetic/natural-affine.el:31` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/arithmetic/natural-affine.el#L31)

从此模块导入并启用 naturalOrderNotation 后，裸 arith 使用完整的离散定律组。

```el-signature
export fn nat_arithmetic_rules(): And(naturalAffineLaws(),
	And(forall(a: Natural, b: Natural) => Eq(Natural, mul(a, b), mul(b, a)),
	And(divisionLaws(), And(forall(a: Natural, b: Natural, h: Le(b, a)) => Eq(Natural, add(sub(a, b), b), a), subtractionCases()))))
```

**返回类型**：[`And`](../proof/logic.md#api-9556cb62a74531299a24)(`naturalAffineLaws`(),
	[`And`](../proof/logic.md#api-9556cb62a74531299a24)(`forall`(a: [`Natural`](../../number/integer-types.md#api-8ac361966b3f4b035f56), b: [`Natural`](../../number/integer-types.md#api-8ac361966b3f4b035f56)) => [`Eq`](../../language/proofs.md#api-d323fe4b5742a94294fc)([`Natural`](../../number/integer-types.md#api-8ac361966b3f4b035f56), `mul`(`a`, `b`), `mul`(`b`, `a`)),
	[`And`](../proof/logic.md#api-9556cb62a74531299a24)(`divisionLaws`(), [`And`](../proof/logic.md#api-9556cb62a74531299a24)(`forall`(a: [`Natural`](../../number/integer-types.md#api-8ac361966b3f4b035f56), b: [`Natural`](../../number/integer-types.md#api-8ac361966b3f4b035f56), h: `Le`(`b`, `a`)) => [`Eq`](../../language/proofs.md#api-d323fe4b5742a94294fc)([`Natural`](../../number/integer-types.md#api-8ac361966b3f4b035f56), `add`(`sub`(`a`, `b`), `b`), `a`), `subtractionCases`()))))

未解析：`naturalAffineLaws`、`forall`、`mul`、`a`、`b`、`divisionLaws`、`Le`、`add`、`sub`、`subtractionCases`

### 示例：由倍数上界推出整数界

```el
fn floorHalf(x: Natural, h: Le(add(x, x), Natural.succ(Natural.zero()))): Le(x, Natural.zero()) => prove { arith }
```
