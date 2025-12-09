```markdown
# 电偶极子场可视化 (Electric Dipole Field Visualization)

<p align="center">
  <img src="https://img.shields.io/github/stars/HLLi001/Electric-Dipole-Field-Visualization?style=social" alt="GitHub stars">
  <img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="License">
  <img src="https://img.shields.io/badge/python-3.8%2B-brightgreen" alt="Python version">
  <img src="https://img.shields.io/badge/状态-课程作业-yellow" alt="Status">
</p>

## 📖 目录
- [✨ 特性](#-特性)
- [🎯 项目简介](#-项目简介)
- [⚡ 快速开始](#-快速开始)
- [📊 可视化效果](#-可视化效果)
- [🔧 安装与使用](#-安装与使用)
- [📈 物理模型](#-物理模型)
- [📁 项目结构](#-项目结构)
- [🤝 贡献](#-贡献)
- [📄 许可证](#-许可证)
- [🙏 致谢](#-致谢)

## ✨ 特性

| 特性 | 描述 |
|------|------|
| ✅ **精确物理计算** | 基于电偶极子的解析解计算电势和电场分布 |
| ✅ **完整电力线追踪** | 手动算法确保所有电力线从正电荷到负电荷的完整连接 |
| ✅ **多级等势线** | 自动生成合理的等势线级别，清晰展示电势分布 |
| ✅ **专业可视化** | 高质量图形输出，支持颜色编码和标签标注 |
| ✅ **交互式界面** | 直接在UI窗口中显示结果，无需额外配置 |
| ✅ **轻量级依赖** | 仅需NumPy和Matplotlib两个核心库 |

## 🎯 项目简介

本项目是**2025年秋季学期《电磁场与电磁波》课程专题作业**的实现，用于可视化电偶极子的电场分布。项目提供了完整的电力线和等势线可视化解决方案，帮助理解矢量场（电场）和标量场（电势）的物理特性。

### 作业要求
根据课程专题作业要求，本项目实现了：
1. **电偶极子电力线分布** - 展示从正电荷到负电荷的完整电场线
2. **电偶极子等势线分布** - 显示电势的等值线图
3. **物理验证分析** - 包含电势热图和剖面图用于验证计算精度

## ⚡ 快速开始

### 环境要求
- Python 3.8+
- NumPy 1.24.3+
- Matplotlib 3.7.1+

### 一步安装运行
```bash
# 克隆项目
git clone https://github.com/HLLi001/Electric-Dipole-Field-Visualization.git
cd Electric-Dipole-Field-Visualization

# 安装依赖
pip install -r requirements.txt

# 运行可视化程序
python elec.py
```

## 📊 可视化效果

### 主程序输出
运行`elec.py`后，你将看到：

#### 1. 主可视化窗口
<p align="center">
  <em>电偶极子的等势线（左）和电力线（右）分布</em>
</p>

- **左侧：等势线图**
  - 红色表示高电势，蓝色表示低电势
  - 绿色虚线为零电势线（x=0中垂线）
  - 电荷附近等势线密集弯曲，远处稀疏近似圆形

- **右侧：电力线图**
  - 彩虹色编码：不同角度使用不同颜色
  - 箭头指示电场方向
  - 所有电力线完整连接正负电荷

#### 2. 验证分析窗口
- **电势热图**：显示整个区域的电势分布
- **电势剖面图**：显示沿x轴（y=0）的电势变化

#### 3. 3D可视化窗口（可选）
- 显示电势的三维分布
- 帮助理解等势面的空间形态

## 🔧 安装与使用

### 详细安装步骤
conda virtual environment is recommended.
```bash
# 1. 克隆项目到本地
git clone https://github.com/HLLi001/Electric-Dipole-Field-Visualization.git

# 2. 进入项目目录
cd Electric-Dipole-Field-Visualization

# 3. 创建虚拟环境（推荐）
conda create -n elec python=3.9

# 4. 激活虚拟环境
conda activate elec

# 5. 安装依赖
pip install -r requirements.txt

# 6. 运行程序
python elec.py
```

### 参数调整
在`elec.py`中可直接修改物理参数：

```python
# 第24-26行附近
d = 1.0      # 电荷间距 (m) - 可修改为2.0、0.5等
q = 1.0e-9   # 电荷量 (C) - 可调整大小
k = 1/(4*np.pi*8.854e-12)  # 真实的物理常数

# 第33-34行附近（网格范围）
x = np.linspace(-3, 3, 400)  # x轴范围，[-3, 3]可改为[-5, 5]等
y = np.linspace(-3, 3, 400)  # y轴范围
```

### 运行结果保存
运行结果示例在`results/`目录中：
- `results/elec.png` - 主可视化结果

## 📈 物理模型

### 理论基础
基于点电荷的电偶极子模型：

**电势分布**：
```
V(r) = kq(1/r₁ - 1/r₂)
```
其中：
- r₁ = |r - r₊| (到正电荷的距离)
- r₂ = |r - r₋| (到负电荷的距离)
- k = 1/(4πε₀) (库仑常数)

**电场分布**：
```
E(r) = -∇V = kq[(r - r₊)/r₁³ - (r - r₋)/r₂³]
```

### 数值方法
- **电势计算**：直接使用解析公式，避免数值误差
- **电场计算**：解析梯度计算，确保准确性
- **电力线追踪**：从正电荷发射，沿电场方向逐步积分
- **等势线生成**：基于电势分布的统计特征自动分级

### 验证指标
- **物理常数**：使用真实的真空介电常数ε₀ = 8.854e-12 F/m
- **对称性检验**：电场分布关于原点对称
- **边界条件**：满足无穷远处电势为零

## 📁 项目结构

```
Electric-Dipole-Field-Visualization/
├── .vscode/                    # VSCode编辑器配置
├── results/                    # 程序运行结果输出目录
│   ├── elec.png                # 输出结果示例
│
├── elec.py                     # 主程序文件
├── requirements.txt            # Python依赖列表
├── README.md                   # 项目说明文档
└── .gitignore                  # Git忽略配置
```

### 代码模块说明
`elec.py`包含以下主要功能模块：

```python
# 1. 参数设置模块
#    设置电荷参数、网格范围、物理常数等

# 2. 电势计算模块
#    计算电偶极子的电势分布V(x,y)

# 3. 电场计算模块
#    计算电场分量Ex, Ey和场强大小

# 4. 等势线绘制模块
#    绘制等势线并添加标签

# 5. 电力线绘制模块
#    绘制彩色电力线，表示电场强度和方向

# 6. 验证分析模块
#    生成附加分析图，验证计算准确性

# 7. 数据保存模块
#    保存计算结果和图片
```

## 🤝 贡献

欢迎提交Issue或Pull Request来改进本项目！

### 贡献流程
1. Fork 本仓库
2. 创建功能分支 (`git checkout -b feature/新功能`)
3. 提交更改 (`git commit -m '添加新功能'`)
4. 推送到分支 (`git push origin feature/新功能`)
5. 开启 Pull Request

### 待开发功能
- [ ] 磁偶极子磁场可视化
- [ ] 不等量同号电荷等势面

## 📄 许可证

本项目基于 **MIT 许可证** 开源。

```
MIT License

Copyright (c) 2025 HLLi001

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## 🙏 致谢

### 课程支持
- **课程名称**：电磁场与电磁波
- **学期**：2025年秋季学期
- **专题作业**：用于刻画矢量场和标量场的"场图"
- **提交时间**：2025年12月31日前

### 技术感谢
- [NumPy](https://numpy.org/) - 科学计算基础库
- [Matplotlib](https://matplotlib.org/) - 高质量绘图库
- [Python](https://www.python.org/) - 编程语言

### 引用
如果您在课程作业或研究中使用了本项目，请引用：
```
电偶极子场可视化系统, 2025, GitHub repository, 
https://github.com/HLLi001/Electric-Dipole-Field-Visualization
```

---

<p align="center">
  <strong>⚡ 探索电场的奥秘，从可视化开始 ⚡</strong>
</p>

<p align="center">
  <small>如果这个项目对您的学习有帮助，请给个 ⭐️ 支持！</small>
</p>

<p align="center">
  <a href="#电偶极子场可视化-electric-dipole-field-visualization">回到顶部</a>
</p>
```
