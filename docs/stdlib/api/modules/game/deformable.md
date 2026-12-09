# game/deformable.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/game.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 可变形网格与材料 {#api-767db9ad0ba58a5cd045}

源码：`src/stdlib/game/deformable.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/deformable.el#L1)

定义静止网格、材料系数和可交给求解器的配置。

## DeformableSpec {#api-138a9acb934b5d049228}

源码：`src/stdlib/game/deformable.el:83` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/deformable.el#L83)

校验同类的网格和材料并保留静止网格快照。质量和接触厚度须为有限正数，材料系数须有限且非负。读取网格会得到独立的数组。

```el-signature
export @assign(mode: "shared") class DeformableSpec
```

### 示例：用调用方已有的壳网格和壳材料建立配置

```el
// @external clothMesh: DeformableMesh, clothMaterial: DeformableMaterial
import { DeformableSpec } from "el:game/deformable.el"
let clothSpec = DeformableSpec(clothMesh, clothMaterial, mass: 1, contactThickness: 0.01)
```
