from fpdf import FPDF
import os

# 图片路径
image_path = "f:\\测试\\微信图片_20260305185328_345_76.jpg"
# 输出PDF路径
output_path = "F:\\笔记大全\\weitao_note\\获得奖项\\2025年第十一届全国大学生物理实验竞赛三等奖.pdf"

# 检查图片是否存在
if not os.path.exists(image_path):
    print(f"图片文件不存在: {image_path}")
    exit(1)

# 创建PDF对象
pdf = FPDF()
pdf.add_page()

# 添加图片
from PIL import Image
with Image.open(image_path) as img:
    img_width, img_height = img.size

# 计算图片在PDF中的尺寸（保持比例）
pdf_width = pdf.w - 40  # 左右各留20mm边距
img_ratio = img_width / img_height
if img_ratio > 1:
    # 横向图片
    img_width_pdf = pdf_width
    img_height_pdf = img_width_pdf / img_ratio
else:
    # 纵向图片
    img_height_pdf = 150  # 设置最大高度
    img_width_pdf = img_height_pdf * img_ratio

# 添加图片
pdf.image(image_path, x=20, y=20, w=img_width_pdf, h=img_height_pdf)

# 保存PDF
pdf.output(output_path)
print(f"PDF已创建: {output_path}")
