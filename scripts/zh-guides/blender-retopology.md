# 可编辑重拓扑

需要从源对象创建可编辑表面并检查偏差时使用。`retopo.setup_surface` 生成普通网格，不依赖修改器栈，可在 Blender 标准网格工具中直接编辑顶点和面。

1. 用 `retopo.project` 以最近点方式将顶点贴到源表面，结果直接写入顶点坐标，不添加 Shrinkwrap 修改器。用 `retopo.transfer_layers` 按最近顶点关系把源顶点组和颜色属性复制到目标。
2. 用 `retopo.validate` 对照 `maxDeviation` 和 `maxPoleValence`。超限时返回 `handover: true` 及问题描述，转人工修整，不能据此认定结果合格。
3. 保存后重开，复查标准网格数据的顶点坐标、顶点组和颜色属性都还在，再做一次验证。

体素重建和 Quadriflow 产生自动拓扑，不能宣传为专业手工重拓扑。`retopo.setup_surface` 与 `retopo.project` 的结果只作为起点，投入生产前还需人工审看和编辑。
