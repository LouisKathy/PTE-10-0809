#!/usr/bin/env python3
"""把 29 张「AI 评分详情」弹窗截图裁出白色弹窗，按 #题库编号 挂到对应题目，命名为 xxb 文件。

映射来源：逐张 OCR 弹窗左上角的 `#题库编号 评分详情`（口语 24 张）；
写作/听力的弹窗是「AI 评分」版式没有编号，逐张肉眼读作文/答案正文与主图比对确认（5 张）。
**不要假设 docx/文件名顺序 = 题号顺序**——本套实测顺序恰好一致，但仍是逐张核对过的。
"""
import os

from crop_modals import crop

# 源文件 -> (输出目录, 输出文件名)
MAP = {
    # 口语：弹窗左上角 #ID 与主图标题 #ID 一一对应
    'speaking_3.png':  ('speaking', 'S01b_RA_955_Scarce_Land.png'),
    'speaking_4.png':  ('speaking', 'S02b_RA_958_Diverse_Population.png'),
    'speaking_5.png':  ('speaking', 'S03b_RA_960_Health_Budget.png'),
    'speaking_6.png':  ('speaking', 'S04b_RA_963_Fence.png'),
    'speaking_7.png':  ('speaking', 'S05b_RA_660_Procrastination.png'),
    'speaking_8.png':  ('speaking', 'S06b_RA_653_The_Astrophysics_Division.png'),
    'speaking_9.png':  ('speaking', 'S07b_RA_768_Two-pronged_Policy.png'),
    'speaking_10.png': ('speaking', 'S08b_RS_1271.png'),
    'speaking_11.png': ('speaking', 'S09b_RS_1264.png'),
    'speaking_12.png': ('speaking', 'S10b_RS_1260.png'),
    'speaking_13.png': ('speaking', 'S11b_RS_1256.png'),
    'speaking_14.png': ('speaking', 'S12b_RS_1254.png'),
    'speaking_15.png': ('speaking', 'S13b_RS_1250.png'),
    'speaking_16.png': ('speaking', 'S14b_RS_2277.png'),
    'speaking_17.png': ('speaking', 'S15b_RS_1249.png'),
    'speaking_18.png': ('speaking', 'S16b_RS_1252.png'),
    'speaking_19.png': ('speaking', 'S17b_RS_1259.png'),
    'speaking_20.png': ('speaking', 'S18b_RS_1263.png'),
    'speaking_21.png': ('speaking', 'S19b_DI_1153_Waste_Management.png'),
    'speaking_22.png': ('speaking', 'S20b_DI_1151_Exam_Scores.png'),
    'speaking_23.png': ('speaking', 'S21b_DI_1142_Sneakers.png'),
    'speaking_24.png': ('speaking', 'S22b_RTS-C_10_Addressing_Pet_Care.png'),
    'speaking_25.png': ('speaking', 'S23b_RTS-C_11_Addressing_Shared_Kitchen_Hygiene.png'),
    'speaking_26.png': ('speaking', 'S24b_RTS-C_12_A_Messy_Gym.png'),
    # 写作/听力：「AI 评分」版式无编号，按正文内容核对
    'writing_1.png':   ('writing', 'W01b_SWT-C_31_Lost_City_of_Atlantis.png'),
    'writing_2.png':   ('writing', 'W02b_SWT-C_32_Fostering_a_Sense.png'),
    'writing_3.png':   ('writing', 'W03b_WE-C_28_Community_Reading.png'),
    'writing_4.png':   ('writing', 'W04b_WE-C_4_Strategies_to_Stand_Out_in_a_Crowded_Market.png'),
    'listening_2.png': ('listening', 'L01b_SST-C_28_Animal_Talk.png'),
}


def main():
    for src, (part, name) in MAP.items():
        out = os.path.join('cropped_questions', part)
        os.makedirs(out, exist_ok=True)
        box = crop(os.path.join('original_screenshots', src), os.path.join(out, name))
        print('%-18s -> %-58s %s' % (src, name, box))
    print('\n共 %d 张弹窗' % len(MAP))


if __name__ == '__main__':
    main()
