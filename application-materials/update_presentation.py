import os
import pptx

PPT_PATH = '/Users/mac/Desktop/vue-dashboard/application-materials/求职综合展示_前端开发工程师.pptx'
MANUS_PPT_PATH = '/Users/mac/Desktop/vue-dashboard/manus-slides/前端开发工程师求职综合展示.pptx'
ASSETS_DIR = '/Users/mac/Desktop/vue-dashboard/application-materials/deck_clean_assets'

prs = pptx.Presentation(PPT_PATH)

def replace_picture(slide, shape_name, new_image_path):
    with open(new_image_path, 'rb') as f:
        new_bytes = f.read()
    
    for s in slide.shapes:
        if s.shape_type == pptx.enum.shapes.MSO_SHAPE_TYPE.PICTURE and s.name == shape_name:
            blip = s._element.xpath('.//a:blip')[0]
            rId = blip.attrib['{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed']
            part = slide.part.related_part(rId)
            part._blob = new_bytes
            print(f"Replaced picture {shape_name} with {os.path.basename(new_image_path)}")
            return True
    return False

# ==========================================
# 1. Slide 1 (Cover)
# ==========================================
slide1 = prs.slides[0]
replace_picture(slide1, 'cover-visual', os.path.join(ASSETS_DIR, 'cover_visual.jpg'))

for s in slide1.shapes:
    if s.has_text_frame:
        for p in s.text_frame.paragraphs:
            if 'Vue 3 方向' in p.text:
                p.text = '李博 · Vue 3 方向 · 目标岗位：前端开发实习生'
            elif '电话：' in p.text or '四川泸州' in p.text or '四川化工职业技术学院' in p.text:
                p.text = '四川化工职业技术学院 · 计算机应用技术 · 18828614514'

# ==========================================
# 2. Slide 2 (Profile)
# ==========================================
slide2 = prs.slides[1]
replace_picture(slide2, 'profile-visual', os.path.join(ASSETS_DIR, 'profile_visual.jpg'))

for s in slide2.shapes:
    if s.has_text_frame:
        for p in s.text_frame.paragraphs:
            if '计算机专业 · 专科大二在读' in p.text or '四川化工职业技术学院' in p.text:
                p.text = '四川化工职业技术学院 · 大二在读'
            elif '2026 年 3 月起系统自学前端' in p.text:
                p.text = '计算机应用技术专业（2027 届），2026 年 3 月起系统自学前端，课程学习与项目实践并行推进。'

# ==========================================
# 3. Slide 3 (Skills)
# ==========================================
slide3 = prs.slides[2]
replace_picture(slide3, 'skills-visual', os.path.join(ASSETS_DIR, 'skills_visual.jpg'))

for s in slide3.shapes:
    if s.has_text_frame:
        for p in s.text_frame.paragraphs:
            if '正在加强' in p.text or '以上均为学习中内容' in p.text or '持续进阶' in p.text:
                p.text = '持续进阶：算法与数据结构（备战蓝桥杯 C 组）、TypeScript 类型系统进阶、前端工程化与测试实践。'

# ==========================================
# 4. Slide 4 (Project Dashboard)
# ==========================================
slide4 = prs.slides[3]
replace_picture(slide4, 'project-dashboard-visual', os.path.join(ASSETS_DIR, 'project_dashboard_visual.jpg'))

for s in slide4.shapes:
    if s.has_text_frame:
        for p in s.text_frame.paragraphs:
            if '右侧为界面示意图' in p.text or '右侧为项目真实运行界面' in p.text:
                p.text = '右侧为项目真实运行界面（TodoList 核心交互与状态流）。'

# ==========================================
# 5. Slide 5 (Project Other)
# ==========================================
slide5 = prs.slides[4]
replace_picture(slide5, 'project-other-visual', os.path.join(ASSETS_DIR, 'project_other_visual.jpg'))

for s in slide5.shapes:
    if s.has_text_frame:
        for p in s.text_frame.paragraphs:
            if '课程之外的自主实践' in p.text or '核心项目之外' in p.text:
                p.text = '核心项目之外的自主技术实践与开源探索。'

# ==========================================
# 6. Slide 6 (Evidence)
# ==========================================
slide6 = prs.slides[5]
replace_picture(slide6, 'evidence-img-1', os.path.join(ASSETS_DIR, 'evidence_img_1.jpg'))
replace_picture(slide6, 'evidence-img-2', os.path.join(ASSETS_DIR, 'evidence_img_2.jpg'))
replace_picture(slide6, 'evidence-img-3', os.path.join(ASSETS_DIR, 'evidence_img_3.jpg'))
replace_picture(slide6, 'evidence-img-4', os.path.join(ASSETS_DIR, 'evidence_img_4.jpg'))

for s in slide6.shapes:
    if s.has_text_frame:
        for p in s.text_frame.paragraphs:
            if '我如何证明自己的能力' in p.text or '核心量化成果' in p.text:
                p.text = '核心量化成果与实践记录'
            elif '以下均为可核验的学习记录' in p.text or '构建扎实可信' in p.text:
                p.text = '坚持“动手编码 + 深入原理 + 博客沉淀”，构建扎实可信的技术基本盘。'
            elif '注：课程进度' in p.text or '所有项目源码' in p.text:
                p.text = '所有项目源码与技术复盘均可在 GitHub 与个人博客（interaktor / Hexo）持续查阅验证。'

# ==========================================
# 7. Slide 7 (Plan)
# ==========================================
slide7 = prs.slides[6]
replace_picture(slide7, 'plan-visual', os.path.join(ASSETS_DIR, 'plan_visual.jpg'))

# ==========================================
# 8. Slide 8 (Closing)
# ==========================================
slide8 = prs.slides[7]
replace_picture(slide8, 'background-image', os.path.join(ASSETS_DIR, 'closing_background.jpg'))

for s in slide8.shapes:
    if s.has_text_frame:
        for p in s.text_frame.paragraphs:
            if '目标岗位：' in p.text or '李博 · 前端开发工程师' in p.text:
                p.text = '李博 · 前端开发工程师'
            elif '以真实项目' in p.text or '求职意向：' in p.text:
                p.text = '求职意向：前端开发实习生（2027 届） ｜ 期望城市：成都 / 泸州 / 支持异地与远程'
            elif '联系方式与简历' in p.text or '四川化工职业技术学院' in p.text or '电话：' in p.text:
                p.text = '四川化工职业技术学院 · 计算机应用技术 ｜ 电话：18828614514 ｜ 邮箱：3657819893@qq.com'

prs.save(PPT_PATH)
prs.save(MANUS_PPT_PATH)
print("SUCCESS: Updated both PPTX files with Option A info!")
