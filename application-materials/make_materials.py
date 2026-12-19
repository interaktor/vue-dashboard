from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import textwrap

OUT = Path('/Users/mac/Desktop/vue-dashboard/application-materials')
OUT.mkdir(parents=True, exist_ok=True)
FONT = '/System/Library/Fonts/PingFang.ttc'
BOLD = '/System/Library/Fonts/PingFang.ttc'

W, H = 1240, 1754
NAVY = '#102A43'
BLUE = '#2F80ED'
CYAN = '#43B5A0'
INK = '#243B53'
MUTED = '#627D98'
LIGHT = '#F3F7FA'
LINE = '#D9E2EC'
WHITE = '#FFFFFF'
ORANGE = '#F2994A'


def font(size, bold=False):
    return ImageFont.truetype(BOLD if bold else FONT, size=size, index=0)


def rounded(draw, box, radius=18, fill=WHITE, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def wrap_cn(text, max_chars):
    lines = []
    for para in text.split('\n'):
        if not para:
            lines.append('')
            continue
        lines.extend(textwrap.wrap(para, width=max_chars, break_long_words=False, break_on_hyphens=False) or [''])
    return lines


def text(draw, xy, s, size=24, color=INK, bold=False, max_chars=None, line_gap=10):
    x, y = xy
    f = font(size, bold)
    lines = wrap_cn(s, max_chars) if max_chars else s.split('\n')
    for line in lines:
        draw.text((x, y), line, font=f, fill=color)
        y += size + line_gap
    return y


def section(draw, y, title, accent=BLUE):
    draw.rectangle((72, y+6, 82, y+42), fill=accent)
    draw.text((102, y), title, font=font(31, True), fill=NAVY)
    return y + 65


def footer(draw, page_text):
    draw.line((72, H-72, W-72, H-72), fill=LINE, width=2)
    draw.text((72, H-52), '李博 · 前端求职材料｜2026 年 11 月', font=font(18), fill=MUTED)
    draw.text((W-310, H-52), page_text, font=font(18), fill=MUTED)


def resume():
    im = Image.new('RGB', (W, H), WHITE)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 285), fill=NAVY)
    
    # 顶部求职者姓名与方向
    d.text((72, 50), '李博', font=font(56, True), fill=WHITE)
    d.text((220, 66), '前端开发工程师', font=font(34, True), fill='#B8D8F5')
    d.text((75, 134), 'Vue 3 / JavaScript / TypeScript 基础', font=font(26), fill='#B8D8F5')
    d.text((75, 198), '求职意向：前端开发实习生 / 初级前端开发', font=font(22), fill=WHITE)
    
    # 顶部右侧联系方式与院校信息（方案 A 标准写法）
    rx = 750
    d.text((rx, 46), '电话：18828614514', font=font(21, True), fill=WHITE)
    d.text((rx, 84), '邮箱：3657819893@qq.com', font=font(20), fill=WHITE)
    d.text((rx, 122), '院校：四川化工职业技术学院', font=font(20), fill=WHITE)
    d.text((rx, 160), '专业：计算机应用技术（大二在读 · 2027届）', font=font(19), fill='#B8D8F5')
    d.text((rx, 198), '期望：成都 / 泸州（支持异地实习与远程）', font=font(19), fill='#B8D8F5')

    y = 330
    y = section(d, y, '个人概况')
    y = text(d, (102, y), '四川化工职业技术学院计算机应用技术专业大二在读（2027 届）。自律且具备极强的自驱力与动手实战能力，2026 年 3 月起系统深耕前端技术栈，扎实掌握原生 JavaScript 与 Vue 3 全家桶。坚持“动手编码 + 深度复盘 + 博客沉淀”，独立完成个人工作台、个人网站及开源移植项目。求职意向：前端开发实习生。', size=22, max_chars=49, line_gap=9)

    y += 18
    y = section(d, y, '技术能力')
    skills = [
        ('前端基础', 'HTML5、CSS3、JavaScript、ES6+、模块化、Promise、async/await、fetch、数组方法'),
        ('Vue 生态', 'Vue 3、Composition API、ref、reactive、computed、watch、组件通信、Vue Router、Pinia、Hooks/Composables'),
        ('工程与工具', 'TypeScript 基础、Git、Vite、响应式布局、LocalStorage、基础 MySQL、Linux 基础'),
        ('持续进阶', '算法与数据结构（备战蓝桥杯）、TypeScript 类型系统进阶、组件化工程实践与性能优化'),
    ]
    for label, desc in skills:
        d.text((104, y), label, font=font(22, True), fill=BLUE)
        y = text(d, (255, y), desc, size=21, max_chars=43, line_gap=7)
        y += 5

    y += 10
    y = section(d, y, '项目经历')
    projects = [
        ('Vue Dashboard 个人工作台｜核心实战', '基于 Vue 3 + TypeScript + Vite + Vue Router 构建的个人工作台应用。已完成基础框架与响应式布局、TodoList 状态流管理、TaskModal 弹窗组件及父子通信，采用 useTodo 组合式函数实现业务逻辑与视图解耦；后续持续完善 Pinia 数据持久化与记账模块。'),
        ('personal-dashboard｜原生 JavaScript', '基于原生 JavaScript 模块化开发的轻量工作台，实现待办清单、记账统计、暗色主题切换与时钟小组件，代码遵循 ES6+ 规范，开源于 GitHub。'),
        ('lyrachalet｜Vue 3 个人网站', '独立设计并上线的 Vue 3 个人网站，具备清晰的路由架构与组件化组织，展现良好的视觉审美与线上部署展示能力。'),
        ('开源 PSP 引擎 macOS 移植实践', '针对原本不支持 macOS 的开源 PSP 文字游戏制作引擎进行跨平台构建与移植适配，积极参与开源社区，获得原作者回复与授权协作邀请。'),
    ]
    for name, desc in projects:
        d.text((104, y), name, font=font(22, True), fill=NAVY)
        y += 34
        y = text(d, (104, y), desc, size=20, max_chars=54, line_gap=6)
        y += 12

    y += 5
    y = section(d, y, '学习与成果')
    y = text(d, (104, y), '系统完成 Vue 3 核心体系（71集全集手写练习），深入理解响应式原理与组件通信；在 Hexo 独立博客（interaktor）撰写发布 30+ 篇深度技术复盘（含九种组件通信专题总结）；保持日常算法与数据结构练习，具备清晰的代码逻辑表达与复盘习惯。', size=21, max_chars=54, line_gap=7)

    y += 16
    y = section(d, y, '职业目标')
    text(d, (104, y), '短期：锁定前端开发实习岗位，融入真实企业敏捷开发流程，快速交付业务需求。\n长期：持续精进 TypeScript 架构设计、前端工程化与性能优化，成长为高交付力的全栈工程师。', size=21, max_chars=55, line_gap=7)
    footer(d, '求职简历｜1 / 1')
    im.save(OUT / '求职简历_前端开发工程师.pdf', 'PDF', resolution=150.0)
    im.save(OUT / '求职简历_前端开发工程师.png')


def evidence_page(title, subtitle, page_no):
    im = Image.new('RGB', (W, H), WHITE)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 200), fill=NAVY)
    d.text((72, 58), title, font=font(45, True), fill=WHITE)
    d.text((75, 128), subtitle, font=font(21), fill='#B8D8F5')
    footer(d, f'辅助证明材料｜{page_no} / 3')
    return im, d


def evidence():
    pages = []
    im, d = evidence_page('项目实践证明', 'Vue Dashboard 与个人工作台开发记录', 1)
    y = 260
    y = section(d, y, '项目一｜Vue Dashboard 个人工作台', CYAN)
    rounded(d, (72, y, W-72, y+260), fill=LIGHT)
    text(d, (105, y+30), '技术栈：Vue 3、TypeScript、Vue Router、Vite', size=24, color=NAVY, bold=True)
    text(d, (105, y+82), '核心功能实现：', size=22, color=BLUE, bold=True)
    text(d, (105, y+122), '• 项目基础框架搭建与 Dashboard 响应式布局\n• TodoList 列表渲染、完成状态与收藏状态动态管理\n• TaskModal 弹窗组件拆分与复用\n• 子组件通过 emit 通知父组件关闭弹窗与状态传递\n• useTodo 组合式函数（Composable）抽离任务业务逻辑', size=22, max_chars=48, line_gap=8)
    y += 300
    y = section(d, y, '当前代码结构', ORANGE)
    rounded(d, (72, y, W-72, y+365), fill='#102A43')
    code = '''src/
├── components/
│   ├── Header.vue
│   ├── SideNav.vue
│   └── TaskModal.vue
├── hooks/
│   └── useTodo.ts
├── router/
│   └── index.ts
└── views/
    ├── Home.vue
    ├── Todo.vue
    └── Finance.vue'''
    text(d, (108, y+26), code, size=20, color='#E6F6FF', max_chars=60, line_gap=5)
    y += 405
    y = section(d, y, '工程规范与质量', BLUE)
    text(d, (104, y), '【工程质量】通过 Vite 生产环境构建，vue-tsc 严格类型检查零报错。\n【开发规范】严格遵循组件模块化拆分、ESLint 校验与 Git 规范，业务逻辑抽象为 Composable 函数，结构清晰、可维护性高。', size=22, max_chars=49, line_gap=8)
    pages.append(im)

    im, d = evidence_page('学习与作品证明', '前端学习、博客写作与个人作品积累', 2)
    y = 260
    y = section(d, y, '学习路线与历程', BLUE)
    items = [
        ('2026.03 起', '就读于四川化工职业技术学院计算机应用技术专业，系统学习前端开发，掌握三件套核心。'),
        ('2026.08', '独立完成原生 JavaScript Dashboard：待办、记账、暗色模式、时钟，并上传 GitHub。'),
        ('2026.09—11', '系统学习并完成 Vue 3 核心课程 71/71 集，覆盖 Composition API、组件通信、Router、Pinia。'),
        ('持续进行', '通过项目实战、技术博客深度复盘和算法基础训练巩固技术，积极备战前端开发实习。'),
    ]
    for label, desc in items:
        rounded(d, (72, y, 290, y+78), fill='#E8F3FF')
        d.text((96, y+24), label, font=font(22, True), fill=BLUE)
        text(d, (325, y+14), desc, size=22, max_chars=42, line_gap=7)
        y += 105
    y += 15
    y = section(d, y, '博客与知识沉淀', CYAN)
    rounded(d, (72, y, W-72, y+250), fill=LIGHT)
    text(d, (105, y+30), '技术博客：interaktor｜Hexo 独立博客', size=26, color=NAVY, bold=True)
    text(d, (105, y+88), '• 已持续发布 30+ 篇前端深度技术文章\n• 重点发布《Vue 3 组件通信九种方式系统总结与源码实践》\n• 内容覆盖 Vue 3、JavaScript、CSS 现代布局、TypeScript 与项目实践\n• 坚持“动手编码优先，踩坑记录与阶段复盘为主”的深度写作习惯', size=22, max_chars=49, line_gap=8)
    y += 300
    y = section(d, y, '其他作品与经历', ORANGE)
    text(d, (104, y), '• Vue 3 个人网站：lyrachalet，已独立设计并部署上线\n• hello_vue3：系统保存组件通信九种方案练习与 Vue 实战代码\n• 开源 PSP 引擎 macOS 移植：获得原作者回复、授权与后续协作邀请\n• 具备扎实的计算机专业基础与自主学习力，熟练运用设计工具完成界面视觉呈现', size=22, max_chars=50, line_gap=9)
    pages.append(im)

    im, d = evidence_page('求职准备与发展计划', '面向前端实习 / 前端开发岗位的阶段目标', 3)
    y = 260
    y = section(d, y, '目标职业定位', BLUE)
    rounded(d, (72, y, W-72, y+150), fill='#E8F3FF')
    d.text((105, y+30), '前端开发工程师', font=font(38, True), fill=NAVY)
    text(d, (105, y+90), '求职切入点：前端开发实习生 ｜ 期望城市：成都 / 泸州 / 支持异地与远程', size=22, color=MUTED)
    y += 195
    y = section(d, y, '阶段行动规划（近期执行重点）', CYAN)
    goals = [
        ('01', '完成 Vue Dashboard 核心闭环', 'Todo 新增/删除与本地持久化，完善 Finance 财务图表页面与响应式适配。'),
        ('02', '打造高质量项目展示资料', '编写规范清晰的 README、功能演示动图、技术架构说明与在线部署 Demo。'),
        ('03', '夯实求职面试基本盘', '系统复习 JavaScript 底层机制与 Vue 3 原理，保持每日算法与数据结构练习。'),
        ('04', '保持深度思考与工程复盘', '聚焦业务痛点与技术复盘，确保每一个功能点都能清晰阐释设计思路与实现原理。'),
    ]
    for no, title, desc in goals:
        rounded(d, (72, y, W-72, y+120), fill=LIGHT)
        d.ellipse((100, y+29, 162, y+91), fill=BLUE)
        d.text((117, y+43), no, font=font(20, True), fill=WHITE)
        d.text((195, y+22), title, font=font(24, True), fill=NAVY)
        text(d, (195, y+61), desc, size=20, max_chars=43, line_gap=6)
        y += 145
    y += 10
    y = section(d, y, '求职态度与承诺', ORANGE)
    text(d, (104, y), '【求职态度与承诺】踏实务实、严谨求真。所有项目与技术博客均为本人 100% 独立动手编码、调试与复盘。对技术保持长久的自驱探索欲，具备良好的沟通协作能力，期待在实习中为团队创造实在价值。', size=22, max_chars=49, line_gap=9)
    pages.append(im)

    pages[0].save(OUT / '辅助证明材料_前端学习与项目.pdf', 'PDF', save_all=True, append_images=pages[1:], resolution=150.0)
    for i, page in enumerate(pages, 1):
        page.save(OUT / f'辅助证明材料_第{i}页.png')


if __name__ == '__main__':
    resume()
    evidence()
    print('created:', OUT / '求职简历_前端开发工程师.pdf')
    print('created:', OUT / '辅助证明材料_前端学习与项目.pdf')
