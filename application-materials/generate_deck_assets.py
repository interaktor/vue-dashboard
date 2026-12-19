import os
from PIL import Image, ImageDraw, ImageFont

FONT_PATH = '/System/Library/Fonts/PingFang.ttc'
CODE_FONT_PATH = '/System/Library/Fonts/Menlo.ttc'
OUT_DIR = '/Users/mac/Desktop/vue-dashboard/application-materials/deck_clean_assets'
os.makedirs(OUT_DIR, exist_ok=True)

def font(size, bold=False):
    return ImageFont.truetype(FONT_PATH, size=size, index=0)

def code_font(size, bold=False):
    return ImageFont.truetype(CODE_FONT_PATH, size=size, index=0)

def draw_macos_bar(draw, x, y, width, title=""):
    draw.rounded_rectangle((x, y, x + width, y + 42), radius=10, fill='#1F2937')
    draw.ellipse((x + 16, y + 14, x + 28, y + 26), fill='#FF5F56')
    draw.ellipse((x + 36, y + 14, x + 48, y + 26), fill='#FFBD2E')
    draw.ellipse((x + 56, y + 14, x + 68, y + 26), fill='#27C93F')
    if title:
        tw = len(title) * 9
        draw.text((x + width // 2 - tw // 2, y + 12), title, font=code_font(16), fill='#9CA3AF')

# ==========================================
# 1. Cover Visual (1440x1440)
# ==========================================
def gen_cover():
    W, H = 1440, 1440
    im = Image.new('RGB', (W, H), '#0B132B')
    d = ImageDraw.Draw(im)

    # Subtle tech grid
    for x in range(0, W, 60):
        d.line((x, 0, x, H), fill='#132044', width=1)
    for y in range(0, H, 60):
        d.line((0, y, W, y), fill='#132044', width=1)

    # Glow circle in center
    # Main IDE window
    wx, wy, ww, wh = 100, 120, 1240, 1200
    d.rounded_rectangle((wx, wy, wx + ww, wy + wh), radius=18, fill='#161B22', outline='#30363D', width=2)
    draw_macos_bar(d, wx, wy, ww, "TodoDashboard.vue — vue-dashboard (Vue 3 + TypeScript)")

    # Tab bar
    d.rectangle((wx, wy + 42, wx + 260, wy + 86), fill='#0D1117')
    d.rectangle((wx + 260, wy + 42, wx + ww, wy + 86), fill='#161B22')
    d.text((wx + 25, wy + 54), "📦 TodoDashboard.vue", font=font(17, True), fill='#58A6FF')
    d.text((wx + 285, wy + 54), "useTodo.ts", font=font(17), fill='#8B949E')
    d.text((wx + 415, wy + 54), "types.ts", font=font(17), fill='#8B949E')

    # Code snippet
    code_lines = [
        ("// 1. 基于 Vue 3 组合式 API 与 TypeScript", '#8B949E'),
        ("<script setup lang=\"ts\">", '#FF7B72'),
        ("import { ref, computed, onMounted } from 'vue'", '#79C0FF'),
        ("import { useTodo } from '@/hooks/useTodo'", '#79C0FF'),
        ("import type { TodoItem, FilterType } from '@/types'", '#79C0FF'),
        ("", '#FFFFFF'),
        ("// 2. 状态流管理与响应式驱动", '#8B949E'),
        ("const { todos, addTodo, toggleComplete, activeCount } = useTodo()", '#D2A8FF'),
        ("const filter = ref<FilterType>('all')", '#FFA657'),
        ("const isModalOpen = ref<boolean>(false)", '#FFA657'),
        ("", '#FFFFFF'),
        ("// 3. 计算属性派生", '#8B949E'),
        ("const filteredList = computed(() => {", '#79C0FF'),
        ("  if (filter.value === 'active') return todos.value.filter(t => !t.completed)", '#E6EDF3'),
        ("  if (filter.value === 'completed') return todos.value.filter(t => t.completed)", '#E6EDF3'),
        ("  return todos.value", '#E6EDF3'),
        ("})", '#79C0FF'),
        ("", '#FFFFFF'),
        ("// 4. 生产级工程化就绪", '#8B949E'),
        ("const candidate = { name: '李博', role: '前端开发实习生' }", '#7EE787'),
        ("</script>", '#FF7B72'),
    ]

    cy = wy + 110
    for line, color in code_lines:
        d.text((wx + 50, cy), line, font=code_font(21), fill=color)
        cy += 35

    # Bottom Terminal
    ty = wy + wh - 220
    d.rounded_rectangle((wx + 30, ty, wx + ww - 30, wy + wh - 30), radius=12, fill='#0D1117', outline='#30363D', width=1)
    d.text((wx + 55, ty + 20), "Terminal: vite build", font=code_font(17), fill='#8B949E')
    d.text((wx + 55, ty + 60), "$ vite build && vue-tsc --noEmit", font=code_font(19), fill='#79C0FF')
    d.text((wx + 55, ty + 95), "✓ 38 modules transformed in 280ms.", font=code_font(19), fill='#7EE787')
    d.text((wx + 55, ty + 130), "✓ dist/assets/index.js   142.6 kB │ gzip: 45.2 kB", font=code_font(19), fill='#E6EDF3')
    d.text((wx + 55, ty + 165), "✓ Built successfully. Zero TypeScript errors.", font=code_font(19, True), fill='#7EE787')

    im.save(os.path.join(OUT_DIR, 'cover_visual.jpg'), quality=95)
    print("Cover generated.")

# ==========================================
# 2. Profile Visual (960x1440)
# ==========================================
def gen_profile():
    W, H = 960, 1440
    im = Image.new('RGB', (W, H), '#F8FAFC')
    d = ImageDraw.Draw(im)

    # Main Card
    d.rounded_rectangle((40, 40, W - 40, H - 40), radius=20, fill='#FFFFFF', outline='#E2E8F0', width=2)

    # Header Badge
    d.rounded_rectangle((70, 75, 430, 130), radius=10, fill='#EFF6FF')
    d.text((95, 90), "ROADMAP · 学习与成长路径", font=font(22, True), fill='#1D4ED8')

    # Subtitle
    d.text((70, 155), "从原生基础到现代工程化的进阶轨迹", font=font(26, True), fill='#0F172A')

    # 4 Timeline Steps
    steps = [
        ("01", "基础筑基 · 2026.03 - 2026.05", "HTML5 语义化 / CSS3 Flex & Grid 现代布局\n原生 JavaScript: 闭包、异步 Promise、事件委托\n独立完成模块化原生 JS 工作台 (personal-dashboard)", '#2563EB'),
        ("02", "框架进阶 · 2026.09 - 2026.11", "Vue 3 组合式 API (<script setup lang='ts'>)\n深入掌握 ref / reactive 响应式原理与 watch 依赖追踪\n手写并总结 9 种组件通信方案，精通 Vue Router 与 Pinia", '#0D9488'),
        ("03", "项目实战 · 2026.11 至今", "主导 Vue Dashboard 个人工作台开发，实现任务流解耦\n独立设计并上线个人网站 lyrachalet\n撰写发布 30+ 篇 Hexo 深度技术复盘与踩坑记录", '#D97706'),
        ("04", "求职启航 · 2026 - 2027", "目标岗位：前端开发实习生 / 初级前端开发\n持续加强算法与数据结构训练（备战蓝桥杯）\n快速融入企业团队，保障高质量业务交付", '#7C3AED')
    ]

    sy = 240
    for num, title, desc, color in steps:
        # Connecting line
        if num != "04":
            d.line((115, sy + 40, 115, sy + 250), fill='#E2E8F0', width=3)
        # Node circle
        d.ellipse((90, sy, 140, sy + 50), fill=color)
        d.text((102, sy + 12), num, font=font(22, True), fill='#FFFFFF')

        # Content Card
        d.rounded_rectangle((170, sy - 10, W - 70, sy + 205), radius=14, fill='#F8FAFC', outline='#E2E8F0', width=1)
        d.text((195, sy + 12), title, font=font(24, True), fill='#0F172A')
        
        # Description
        dy = sy + 58
        for line in desc.split('\n'):
            d.text((195, dy), "• " + line, font=font(18), fill='#475569')
            dy += 34

        sy += 250

    # Bottom Pill
    d.rounded_rectangle((70, H - 120, W - 70, H - 65), radius=10, fill='#F1F5F9')
    d.text((115, H - 102), "✔ 代码 100% 独立编写与调试  │  ✔ 坚持深度复盘与文章沉淀", font=font(19, True), fill='#334155')

    im.save(os.path.join(OUT_DIR, 'profile_visual.jpg'), quality=95)
    print("Profile generated.")

# ==========================================
# 3. Skills Visual (360x1440)
# ==========================================
def gen_skills():
    W, H = 360, 1440
    im = Image.new('RGB', (W, H), '#0D1117')
    d = ImageDraw.Draw(im)

    # Editor title
    d.rectangle((0, 0, W, 50), fill='#161B22')
    d.text((20, 15), "TYPESCRIPT INTERFACE", font=code_font(16), fill='#58A6FF')

    code_lines = [
        "// types/todo.ts",
        "export interface Task {",
        "  id: string",
        "  title: string",
        "  completed: boolean",
        "  isStarred?: boolean",
        "  category: string",
        "  createdAt: number",
        "}",
        "",
        "export type Filter =",
        "  | 'all'",
        "  | 'active'",
        "  | 'completed'",
        "",
        "export interface State {",
        "  todos: Task[]",
        "  filter: Filter",
        "  keyword: string",
        "  loading: boolean",
        "}",
        "",
        "export interface User {",
        "  name: string",
        "  phone: string",
        "  email: string",
        "  role: string",
        "}",
        "",
        "// Strict typing",
        "const ok: boolean = true"
    ]

    y = 75
    for i, line in enumerate(code_lines, 1):
        # Line number
        d.text((15, y), f"{i:2d}", font=code_font(15), fill='#484F58')
        # Code
        color = '#8B949E' if line.startswith('//') else ('#FF7B72' if 'interface' in line or 'type' in line or 'export' in line else '#79C0FF')
        d.text((55, y), line, font=code_font(15), fill=color)
        y += 42

    im.save(os.path.join(OUT_DIR, 'skills_visual.jpg'), quality=95)
    print("Skills generated.")

# ==========================================
# 4. Project Dashboard Visual (944x1180)
# ==========================================
def gen_dashboard():
    W, H = 944, 1180
    im = Image.new('RGB', (W, H), '#FFFFFF')
    d = ImageDraw.Draw(im)

    # Frame
    d.rounded_rectangle((20, 20, W - 20, H - 20), radius=16, fill='#F8FAFC', outline='#CBD5E1', width=2)
    draw_macos_bar(d, 20, 20, W - 40, "Vue 3 Dashboard — TodoList (localhost:5173/todo)")

    # Real Screenshot insertion
    src_img_path = '/Users/mac/Desktop/vue-dashboard/application-materials/screenshot_todo.png'
    if os.path.exists(src_img_path):
        screen = Image.open(src_img_path)
        # Crop & fit nicely
        target_w = W - 60
        target_h = int(target_w * (screen.height / screen.width))
        if target_h > H - 180:
            target_h = H - 180
            target_w = int(target_h * (screen.width / screen.height))
        
        screen_resized = screen.resize((target_w, target_h), Image.Resampling.LANCZOS)
        sx = 20 + (W - 40 - target_w) // 2
        im.paste(screen_resized, (sx, 80))

    # Bottom spec bar
    by = H - 85
    d.rounded_rectangle((40, by, W - 40, by + 50), radius=8, fill='#1E293B')
    d.text((65, by + 14), "Vue 3.4  │  TypeScript  │  Vite  │  Pinia  │  Vue Router  │  组件化解耦", font=font(18, True), fill='#38BDF8')

    im.save(os.path.join(OUT_DIR, 'project_dashboard_visual.jpg'), quality=95)
    print("Dashboard visual generated.")

# ==========================================
# 5. Project Other Visual (1440x1440)
# ==========================================
def gen_project_other():
    W, H = 1440, 1440
    im = Image.new('RGB', (W, H), '#F1F5F9')
    d = ImageDraw.Draw(im)

    # Header
    d.text((80, 80), "PORTFOLIO & OPEN SOURCE", font=code_font(24), fill='#2563EB')
    d.text((80, 125), "个人项目矩阵与技术实践沉淀", font=font(40, True), fill='#0F172A')

    # 4 Cards in 2x2
    cards = [
        (80, 210, 610, 550, "Vue Dashboard 个人工作台", "核心实战", '#2563EB', [
            "技术栈: Vue 3 · TypeScript · Vite · Pinia",
            "状态管理: TodoList 状态流、完成/收藏切换",
            "组件通信: TaskModal 弹窗拆分，emit 事件通知",
            "逻辑抽象: useTodo 组合式函数隔离数据与视图",
            "工程质量: npm run build 与 vue-tsc 生产零报错"
        ]),
        (750, 210, 610, 550, "lyrachalet 个人网站", "线上部署", '#0D9488', [
            "技术栈: Vue 3 · Vue Router · 独立上线",
            "设计风格: 极简复古风 (Zine / IndieWeb 质感)",
            "架构组织: 清晰的单页应用路由与组件划分",
            "线上实战: 具备独立配置、静态打包与部署展示经验",
            "持续维护: 作为个人数字化小自留地持续更新"
        ]),
        (80, 810, 610, 550, "personal-dashboard 原生工作台", "扎实基础", '#D97706', [
            "技术栈: 原生 JavaScript (ES6+) · 模块化",
            "核心功能: 待办清单、记账统计、暗色主题切换",
            "底层逻辑: 彻底掌握 localStorage 封包解包机制",
            "事件委托: 避免重复绑定，高效 DOM 监听管理",
            "开源分享: 模块化组织代码并完整开源于 GitHub"
        ]),
        (750, 810, 610, 550, "开源 PSP 引擎 macOS 移植", "开源协作", '#7C3AED', [
            "技术领域: 跨平台移植 · C++ / 构建工具链",
            "解决痛点: 原引擎不支持 macOS 环境与现代依赖",
            "社区交流: 积极向原作者沟通技术方案并获授权",
            "能力证明: 具备阅读与调试陌生代码库的独立排错力",
            "协作态度: 严谨、尊重开源协议与团队协作规范"
        ])
    ]

    for x, y, w, h, title, tag, tag_color, bullets in cards:
        d.rounded_rectangle((x, y, x + w, y + h), radius=16, fill='#FFFFFF', outline='#CBD5E1', width=2)
        # Tag pill
        d.rounded_rectangle((x + 30, y + 30, x + 160, y + 72), radius=8, fill=tag_color)
        d.text((x + 45, y + 40), tag, font=font(18, True), fill='#FFFFFF')
        # Title
        d.text((x + 30, y + 90), title, font=font(26, True), fill='#0F172A')
        d.line((x + 30, y + 140, x + w - 30, y + 140), fill='#E2E8F0', width=1)
        # Bullets
        by = y + 165
        for b in bullets:
            d.text((x + 30, by), "• " + b, font=font(19), fill='#334155')
            by += 60

    im.save(os.path.join(OUT_DIR, 'project_other_visual.jpg'), quality=95)
    print("Project other generated.")

# ==========================================
# 6. Evidence Images (4 images of 520x520)
# ==========================================
def gen_evidence_cards():
    cards = [
        ('evidence_img_1.jpg', '#EFF6FF', '#93C5FD', '#1E40AF', '71 / 71', 'Vue 3 核心体系', '全集实战手写练习', '组合式 API / 9种组件通信 / 源码理解'),
        ('evidence_img_2.jpg', '#F0FDF4', '#86EFAC', '#166534', '30+ 篇', 'Hexo 独立博客', '持续技术复盘沉淀', 'interaktor 博客，聚焦踩坑与原理推导'),
        ('evidence_img_3.jpg', '#F8FAFC', '#94A3B8', '#0F172A', 'BUILD PASS', '工程化校验零报错', 'Vite 生产构建就绪', 'vue-tsc 严格类型通过，代码严谨'),
        ('evidence_img_4.jpg', '#FAF5FF', '#D8B4FE', '#6B21A8', '9 种方案', '组件通信全解析', '专题长文系统总结', 'Props/Emit, Mitt, Pinia, Provide/Inject')
    ]

    for fname, bg, border, accent, stat, title, tag, desc in cards:
        im = Image.new('RGB', (520, 520), bg)
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((15, 15, 505, 505), radius=20, fill=bg, outline=border, width=3)
        
        # Tag
        d.rounded_rectangle((40, 40, 220, 85), radius=8, fill=accent)
        d.text((55, 50), tag, font=font(18, True), fill='#FFFFFF')

        # Big Stat
        d.text((40, 120), stat, font=font(64, True), fill=accent)

        # Title
        d.text((40, 225), title, font=font(32, True), fill='#0F172A')
        d.line((40, 280, 480, 280), fill=border, width=2)

        # Detail
        d.text((40, 315), "• " + desc, font=font(21), fill='#475569')
        d.text((40, 365), "• 坚持动手编码，拒绝纸上谈兵", font=font(20), fill='#64748B')
        d.text((40, 415), "• 规范化 Git 提交与工程化管理", font=font(20), fill='#64748B')

        im.save(os.path.join(OUT_DIR, fname), quality=95)
    print("Evidence cards generated.")

# ==========================================
# 7. Plan Visual (2560x640)
# ==========================================
def gen_plan():
    W, H = 2560, 640
    im = Image.new('RGB', (W, H), '#F8FAFC')
    d = ImageDraw.Draw(im)

    # Track
    d.line((150, 320, W - 150, 320), fill='#CBD5E1', width=6)

    nodes = [
        (350, "11 月下旬", "Todo 模块收尾 & 规范化", "组件拆分优化、补全 TypeScript 注释\n规范 Git 提交历史，保证工程健壮性", '#2563EB'),
        (950, "12 月上旬", "Pinia 记账模块与持久化", "Finance 财务模块表单校验与图表展示\nPinia 状态持久化与 LocalStorage 联动", '#0D9488'),
        (1550, "12 月下旬", "深色模式与深度复盘", "全局深色主题无缝切换与响应式优化\n撰写 2 篇架构与状态流深度技术复盘", '#D97706'),
        (2150, "01 月上旬", "作品集整合与实习投递", "完善 GitHub README、在线部署 Demo\n复习前端高频原理，积极投递前端实习", '#7C3AED')
    ]

    for x, time_str, title, desc, color in nodes:
        # Glow ring
        d.ellipse((x - 45, 320 - 45, x + 45, 320 + 45), fill='#FFFFFF', outline=color, width=6)
        d.ellipse((x - 22, 320 - 22, x + 22, 320 + 22), fill=color)

        # Time pill above
        d.rounded_rectangle((x - 130, 160, x + 130, 230), radius=12, fill=color)
        d.text((x - 90, 178), time_str, font=font(30, True), fill='#FFFFFF')

        # Content card below
        d.rounded_rectangle((x - 260, 390, x + 260, 580), radius=14, fill='#FFFFFF', outline='#E2E8F0', width=2)
        d.text((x - 235, 415), title, font=font(28, True), fill='#0F172A')
        lines = desc.split('\n')
        d.text((x - 235, 470), lines[0], font=font(21), fill='#475569')
        if len(lines) > 1:
            d.text((x - 235, 510), lines[1], font=font(21), fill='#475569')

    im.save(os.path.join(OUT_DIR, 'plan_visual.jpg'), quality=95)
    print("Plan generated.")

# ==========================================
# 8. Closing Background (2560x1440)
# ==========================================
def gen_closing():
    W, H = 2560, 1440
    im = Image.new('RGB', (W, H), '#0A192F')
    d = ImageDraw.Draw(im)

    # Subtle tech grid
    for x in range(0, W, 80):
        d.line((x, 0, x, H), fill='#112240', width=1)
    for y in range(0, H, 80):
        d.line((0, y, W, y), fill='#112240', width=1)

    # Accent lines
    d.line((0, 720, W, 720), fill='#1E3A8A', width=2)
    d.line((1280, 0, 1280, H), fill='#1E3A8A', width=2)
    d.line((400, 0, 400, H), fill='#0D9488', width=3)

    im.save(os.path.join(OUT_DIR, 'closing_background.jpg'), quality=95)
    print("Closing background generated.")

if __name__ == '__main__':
    gen_cover()
    gen_profile()
    gen_skills()
    gen_dashboard()
    gen_project_other()
    gen_evidence_cards()
    gen_plan()
    gen_closing()
    print("ALL CLEAN VISUAL ASSETS GENERATED SUCCESSFULLY!")


