#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kiểm tra độ dài văn bản trong SPEED_TEXTS
"""

import sys
sys.path.append('./data')
from lessons import SPEED_TEXTS

print("Kiểm tra độ dài các văn bản luyện gõ nhanh:")
print("=" * 50)

max_length = 0
over_limit = []

for i, text in enumerate(SPEED_TEXTS, 1):
    length = len(text)
    print(f"{i:2d}. {length:3d} ký tự - {text[:50]}...")
    
    if length > max_length:
        max_length = length
        
    if length > 250:
        over_limit.append((i, length, text[:50]))

print("\n" + "=" * 50)        
print(f"Tổng số văn bản: {len(SPEED_TEXTS)}")
print(f"Độ dài lớn nhất: {max_length} ký tự")

if over_limit:
    print(f"\nVăn bản vượt quá 250 ký tự: {len(over_limit)} văn bản")
    for num, length, preview in over_limit:
        print(f"  - Văn bản {num}: {length} ký tự - {preview}...")
else:
    print("\n✅ Tất cả văn bản đều dưới 250 ký tự!")