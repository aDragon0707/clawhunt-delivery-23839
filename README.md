# Tide · 固定气嘴的气球膨胀实验

打开 Reference/Tide.blend，从第 1 帧连续播放至 96 帧，24 fps。Envelope 为闭合膜面，保留 Cloth 内压、Bound lip 固定权重和后置细分。体积驱动由关键帧控制，无骨架、几何节点或外部烘焙缓存。重算时重新打开原件，从第 1 帧开始，避免沿用中途的内存缓存。

1–7 帧建立初态，8–75 帧增加目标体积，76–96 帧回落并稳定。检查气嘴和膜面接缝，固定顶点最大漂移应小于 2 mm。正常组的实际体积峰值出现在第 75 帧。[第 75 帧截图](Evidence/04-peak-075.png) 直接取自 [96 帧演示](Evidence/Inflation.mp4)。另附静止、充气和充满三个视图。

## 拆题与复验

任务是在保持摄影机、固定顶点和材质不变的情况下，把目标体积相对初始值的增量调成 75%。仅修改 Cloth 的 target_volume 曲线。在 Reference 目录以 PowerShell 执行，使用本机 Blender 5.0.0 的可执行文件替代 blender。

~~~powershell
foreach ($v in 'normal','off','reduced','combo') {
    blender -b --factory-startup --disable-autoexec Tide.blend --python-exit-code 7 --python inspect_pressure.py -- $v
}
~~~

每次新进程顺序求解，写入同名 JSON。测量时仅临时关闭细分显示，以比较同一网格。逐帧体积和局部包围范围在 [对照表](Evidence/measurements.csv)。末六帧平均体积与初态的比例如下。

|条件|实测|判据|
|---|---:|---|
|正常|2.462|介于 1.85 和 4.95|
|关闭内压|0.981|应在 0.945–1.055，作为无充气反例|
|曲线增量 75%|2.095|大于 1.10 且低于正常组的 94%|
|曲线增量 75% 并降低压力系数 10%|2.036|仍膨胀，低于正常组，气嘴固定|

四组各 96 帧，固定点最大漂移均小于 0.001 mm。此演示用于形变任务，数值不用于真实材料标定。

## 文件与版本

[原始要求](Input/Original.md) 单独存放。Reference 为 5.0.0 版本答案和复测脚本，Evidence 为配套预览。素材原稿与 Cycles 预览由协作项目在 Blender 4.5.3 制作，本版在 Blender 5.0.0 中另存并从新进程复验。预览沿用原始画面，测量以本版 JSON 为准。来源及授权见 [逐文件表](SOURCES.csv) 和 [使用范围](RIGHTS.md)。
