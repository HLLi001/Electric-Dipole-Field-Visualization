# -*- coding: utf-8 -*-
"""
电偶极子可视化 - 修复等势线版本
电力线部分保持原样，修复等势线显示
"""

import numpy as np
import matplotlib.pyplot as plt

# ==================== 字体设置 ====================
plt.rcParams.update({
    'font.sans-serif': ['DejaVu Sans', 'Arial'],
    'axes.unicode_minus': False,
})

# ==================== 参数设置 ====================
d = 1.0          # 电荷间距
q = 1.0          # 电荷量
k = 1.0          # 设k=1简化计算

# 创建更密集的网格以提高精度
x = np.linspace(-2.5, 2.5, 500)
y = np.linspace(-2.5, 2.5, 500)
X, Y = np.meshgrid(x, y)

# ==================== 电势计算 ====================
print("计算电势分布...")
epsilon = 1e-10

# 正负电荷位置
r1 = np.sqrt((X - d/2)**2 + Y**2 + epsilon**2)
r2 = np.sqrt((X + d/2)**2 + Y**2 + epsilon**2)

# 电势（电偶极子电势）
V = k * q * (1/r1 - 1/r2)

# ==================== 电场计算 ====================
print("计算电场分布...")
Ex = k * q * ((X - d/2)/r1**3 - (X + d/2)/r2**3)
Ey = k * q * (Y/r1**3 - Y/r2**3)

# ==================== 创建图形 ====================
fig = plt.figure(figsize=(14, 6))

# ---------- 子图1：等势线（修复版） ----------
ax1 = plt.subplot(1, 2, 1)

print("绘制等势线...")

# ==================== 关键修复：正确设置等势线级别 ====================

# 方法1：计算电势的统计分布，生成合理的等势线级别
V_flat = V.flatten()
V_abs = np.abs(V_flat)

# 移除接近0的值（避免在电荷附近生成过多等势线）
V_nonzero = V_flat[np.abs(V_flat) > 0.01]

if len(V_nonzero) > 0:
    # 获取电势值的百分位数
    percentiles = np.linspace(5, 95, 19)  # 5%, 10%, ..., 95%
    v_percentiles = np.percentile(V_nonzero, percentiles)
    
    # 生成对称的等势线级别
    # 正电势部分
    v_pos = V_flat[V_flat > 0]
    if len(v_pos) > 0:
        v_max_pos = np.percentile(v_pos, 90)  # 取90%分位数，避免极端值
        v_levels_pos = np.linspace(0.05, v_max_pos, 8)  # 正电势的等势线
    else:
        v_levels_pos = []
    
    # 负电势部分
    v_neg = V_flat[V_flat < 0]
    if len(v_neg) > 0:
        v_min_neg = np.percentile(v_neg, 10)  # 取10%分位数
        v_levels_neg = np.linspace(v_min_neg, -0.05, 8)  # 负电势的等势线
    else:
        v_levels_neg = []
    
    # 合并等势线级别（包括0）
    v_levels = np.sort(np.concatenate([v_levels_neg, [0], v_levels_pos]))
else:
    # 备用方案：手动生成等势线级别
    v_max = np.max(np.abs(V_flat)) * 0.8  # 使用80%的最大值
    v_levels = np.linspace(-v_max, v_max, 15)

print(f"生成的等势线级别数量: {len(v_levels)}")
print(f"等势线级别值: {v_levels}")

# 绘制等势线
# 使用更明显的颜色和线宽
colors = plt.cm.RdYlBu(np.linspace(0, 1, len(v_levels)))

for i, level in enumerate(v_levels):
    # 为每条等势线选择颜色（红-黄-蓝渐变）
    if level > 0:
        color = plt.cm.Reds(0.3 + 0.7 * level/max(v_levels))
    elif level < 0:
        color = plt.cm.Blues(0.3 + 0.7 * abs(level)/abs(min(v_levels)))
    else:
        color = 'green'  # 零电势线用绿色
    
    # 绘制单条等势线
    contour_single = ax1.contour(X, Y, V, levels=[level], 
                                colors=[color], 
                                linewidths=2.0 if level == 0 else 1.5,
                                linestyles='-' if level == 0 else '-',
                                alpha=0.8)
    
    # 为主要的等势线添加标签
    if i % 3 == 0:  # 每隔3条添加标签
        ax1.clabel(contour_single, [level], inline=True, 
                  fontsize=8, fmt=lambda x: f'{x:.2f}')

# 添加电势云图作为背景（可选，增强视觉效果）
# 使用alpha透明度，不影响等势线
from matplotlib.colors import LinearSegmentedColormap
cmap_red_blue = LinearSegmentedColormap.from_list('red_blue', ['blue', 'white', 'red'])
im = ax1.imshow(V, extent=[x.min(), x.max(), y.min(), y.max()],
                origin='lower', cmap=cmap_red_blue,
                alpha=0.2, vmin=-np.max(np.abs(V))*0.5, vmax=np.max(np.abs(V))*0.5)

# 标记电荷
ax1.plot(d/2, 0, 'o', markersize=14, markerfacecolor='red', 
         markeredgecolor='black', markeredgewidth=2, label='+q')
ax1.plot(-d/2, 0, 'o', markersize=14, markerfacecolor='blue', 
         markeredgecolor='black', markeredgewidth=2, label='-q')

# 标注零电势线
zero_contour = ax1.contour(X, Y, V, levels=[0], colors=['green'], 
                          linewidths=2.5, linestyles='-')
ax1.clabel(zero_contour, [0], inline=True, fontsize=9, fmt='0.00')

ax1.set_title('Electric Dipole: Equipotential Lines', fontsize=14, pad=15)
ax1.set_xlabel('x')
ax1.set_ylabel('y')
ax1.legend(loc='upper right')
ax1.set_aspect('equal')
ax1.grid(True, alpha=0.2, linestyle=':')

# 添加颜色条显示电势值范围
cbar = plt.colorbar(im, ax=ax1)
cbar.set_label('Electric Potential')

# ---------- 子图2：电力线（保持原样） ----------
ax2 = plt.subplot(1, 2, 2)

print("生成电力线...")

# 电力线追踪函数（保持原样，这部分很好）
def trace_field_line(start_x, start_y, step_size=0.01, max_steps=2000):
    """追踪一条电力线"""
    line_x, line_y = [start_x], [start_y]
    x_current, y_current = start_x, start_y
    
    for _ in range(max_steps):
        r1 = np.sqrt((x_current - d/2)**2 + y_current**2 + epsilon**2)
        r2 = np.sqrt((x_current + d/2)**2 + y_current**2 + epsilon**2)
        
        Ex_point = k * q * ((x_current - d/2)/r1**3 - (x_current + d/2)/r2**3)
        Ey_point = k * q * (y_current/r1**3 - y_current/r2**3)
        
        norm = np.sqrt(Ex_point**2 + Ey_point**2)
        if norm < 1e-10:
            break
            
        dx = Ex_point / norm * step_size
        dy = Ey_point / norm * step_size
        
        x_current += dx
        y_current += dy
        
        if (np.sqrt((x_current + d/2)**2 + y_current**2) < 0.1 or
            abs(x_current) > 2.6 or abs(y_current) > 2.6):
            break
            
        line_x.append(x_current)
        line_y.append(y_current)
    
    return np.array(line_x), np.array(line_y)

# 从正电荷周围发射电力线
n_lines = 36
angles = np.linspace(0, 2*np.pi, n_lines, endpoint=False)

for i, angle in enumerate(angles):
    start_radius = 0.15
    start_x = d/2 + start_radius * np.cos(angle)
    start_y = start_radius * np.sin(angle)
    
    line_x, line_y = trace_field_line(start_x, start_y)
    color = plt.cm.hsv(i / n_lines)
    ax2.plot(line_x, line_y, color=color, linewidth=1.2, alpha=0.8)
    
    if len(line_x) > 10:
        mid_idx = len(line_x) // 2
        if mid_idx > 0 and mid_idx < len(line_x) - 1:
            dx = line_x[mid_idx+1] - line_x[mid_idx-1]
            dy = line_y[mid_idx+1] - line_y[mid_idx-1]
            ax2.arrow(line_x[mid_idx], line_y[mid_idx], 
                     dx*0.3, dy*0.3,
                     head_width=0.05, head_length=0.08,
                     fc=color, ec=color, alpha=0.7)

# 添加反向电力线
for i, angle in enumerate(angles):
    start_radius = 0.15
    start_x = -d/2 + start_radius * np.cos(angle + np.pi)
    start_y = start_radius * np.sin(angle + np.pi)
    
    line_x, line_y = trace_field_line(start_x, start_y, step_size=-0.01)
    color = plt.cm.hsv(i / n_lines)
    ax2.plot(line_x, line_y, color=color, linewidth=1.2, alpha=0.8)

# 标记电荷
ax2.plot(d/2, 0, 'o', markersize=14, markerfacecolor='red', 
         markeredgecolor='black', markeredgewidth=2, label='+q')
ax2.plot(-d/2, 0, 'o', markersize=14, markerfacecolor='blue', 
         markeredgecolor='black', markeredgewidth=2, label='-q')

# 添加几条参考等势线
# 使用与左图相同的等势线级别，但只显示几条
key_levels = v_levels[::3]  # 每隔3条取一条
if len(key_levels) > 0:
    ax2.contour(X, Y, V, levels=key_levels, 
               colors='gray', linewidths=0.8, linestyles='--', alpha=0.4)

ax2.set_title('Electric Dipole: Electric Field Lines', fontsize=14, pad=15)
ax2.set_xlabel('x')
ax2.set_ylabel('y')
ax2.legend(loc='upper right')
ax2.set_aspect('equal')
ax2.grid(True, alpha=0.2, linestyle=':')

# 设置相同范围
for ax in [ax1, ax2]:
    ax.set_xlim(-2.5, 2.5)
    ax.set_ylim(-2.5, 2.5)

# ==================== 添加对比图显示电势分布 ====================
print("生成电势分布热图用于验证...")

fig2, (ax3, ax4) = plt.subplots(1, 2, figsize=(12, 5))

# 子图3：电势热图
im3 = ax3.imshow(V, extent=[x.min(), x.max(), y.min(), y.max()],
                origin='lower', cmap='RdBu_r', aspect='auto')
ax3.plot(d/2, 0, 'ro', markersize=10)
ax3.plot(-d/2, 0, 'bo', markersize=10)
ax3.set_title('Electric Potential Heatmap')
ax3.set_xlabel('x')
ax3.set_ylabel('y')
plt.colorbar(im3, ax=ax3, label='Potential')

# 子图4：电势沿x轴的剖面图（y=0）
ax4.plot(x, V[len(y)//2, :], 'b-', linewidth=2, label='Potential along x-axis')
ax4.axvline(d/2, color='red', linestyle='--', alpha=0.5, label='+q position')
ax4.axvline(-d/2, color='blue', linestyle='--', alpha=0.5, label='-q position')
ax4.axhline(0, color='gray', linestyle=':', alpha=0.5)
ax4.set_title('Potential Profile (y=0)')
ax4.set_xlabel('x')
ax4.set_ylabel('Potential')
ax4.legend()
ax4.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

print("绘图完成！")
print(f"等势线数量: {len(v_levels)} 条")
print(f"电势范围: {V.min():.3f} 到 {V.max():.3f}")