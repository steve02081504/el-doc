# game/reference-frame.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/game.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 三维运动参考系 {#api-b3593f220d76c765120f}

源码：`src/stdlib/game/reference-frame.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/reference-frame.el#L1)

将同一时刻的位姿和速度在相连参考系间换算。

## FrameMotion {#api-04a43fbb8dbf1abc0171}

源码：`src/stdlib/game/reference-frame.el:17` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/reference-frame.el#L17)

描述局部参考系在父参考系中的瞬时运动。pose 将局部坐标变换到父系。
linearVelocity 是局部原点的速度，angularVelocity 是按右手规则表达的角速度。
两者均用父系坐标表示。组合和逆变换的输入由调用方采样在同一物理时刻。

```el-signature
export @assign(mode: "copy") class FrameMotion
```

### 示例：描述沿父系 X 轴移动的参考系

```el
import { Pose, Vec3 } from "el:game/geometry-3d.el"
import { FrameMotion } from "el:game/reference-frame.el"
let motion = FrameMotion(Pose(Vec3(0, 0, 0)), Vec3(1, 0, 0), Vec3(0, 0, 0))
```
