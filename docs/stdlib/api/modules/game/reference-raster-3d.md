# game/reference-raster-3d.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/game.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 无窗口三维参考光栅 {#api-8dbb1e1bfd999686081e}

源码：`src/stdlib/game/reference-raster-3d.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/reference-raster-3d.el#L1)

从固定世界快照生成参考灰度、相机深度与实体标记。

## Camera3D {#api-1639f5b40c14f3432cab}

源码：`src/stdlib/game/reference-raster-3d.el:44` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/reference-raster-3d.el#L44)

相机局部 +Z 朝前，+Y 朝上。垂直视场角以弧度表示。

```el-signature
export @assign(mode: "copy") @readonly(fields: t) class Camera3D
```

### 示例：建立看向正 Z 的相机

```el
import { Pose, Vec3 } from "el:game/geometry-3d.el"
import { Camera3D } from "el:game/reference-raster-3d.el"
let camera = Camera3D(Pose(Vec3(0, 0, 0)), 3 / 2, 1, 5)
```
