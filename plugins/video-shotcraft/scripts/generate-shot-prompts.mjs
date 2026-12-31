#!/usr/bin/env node
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const lib = JSON.parse(fs.readFileSync(path.join(ROOT, 'cards/library.json'), 'utf8'));
const reg = fs.readFileSync(path.join(ROOT, 'cards/style-registry.ts'), 'utf8');

const importMap = {};
for (const m of reg.matchAll(/import \{[^}]*?(\w+)\s+as\s+(D\d+)\s*\} from '\.\/demos\/([^']+)';/g)) {
  const [, sym, alias, rel] = m;
  const tsx = fs.readFileSync(path.join(ROOT, 'cards/demos', `${rel}.tsx`), 'utf8');
  const dm = tsx.match(new RegExp(`export const ${sym}\\s*=\\s*(\\d+)`));
  importMap[alias] = dm ? Number(dm[1]) : 150;
}
const durations = {};
for (const m of reg.matchAll(/"([^"]+)":\s*\{\s*Component:\s*C\d+,\s*defaultDuration:\s*(D\d+|\d+)\s*\}/g)) {
  const [, key, ref] = m;
  durations[key] = /^\d+$/.test(ref) ? Number(ref) : (importMap[ref] ?? 150);
}

const CATEGORIES = [
  { key: 'opening', title: 'Opening & Brand（品牌开场）', blurb: '负责前 3–6 秒定下视觉基调与第一印象：先立品牌名号，或用聚光/拉升/遮罩把观众拉进产品世界。' },
  { key: 'typography', title: 'Typography（文字演绎）', blurb: '用于口号、主张、核心数字或步骤字幕的独立字卡演绎，兼具呼吸位与视觉记忆点。' },
  { key: 'ui-entrance', title: 'UI Entrance（界面入场）', blurb: '让产品截图、卡片墙、集成图谱或列表面板以符合真实物理与空间关系的方式登场。' },
  { key: 'camera', title: 'Camera（2.5D / 3D 运镜）', blurb: '在单一页面或 3D 舞台内通过俯冲、巡航、斜掠与环绕，替代枯燥的多段平切。' },
  { key: 'data', title: 'Data（活体数据图表）', blurb: '把增长、实时监控、用户构成与前后对比变成“有剧情的图表”或可拖拽对比滑块。' },
  { key: 'interaction', title: 'Interaction（交互因果）', blurb: '用打字筛选、拨盘调参、点击切换与语音输入等真实 UI 因果，演活“产品怎么工作”。' },
  { key: 'transition', title: 'Transitions（转场切镜）', blurb: '在两段场景之间通过形状匹配、百叶窗、整屏顶推或翻飞坍缩完成叙事换挡。' },
  { key: 'rhythm', title: 'Rhythm（节拍硬切）', blurb: '卡准音乐鼓点的高密度连闪、色块拍点轮播与速度斜坡，制造全片情绪峰值。' },
  { key: 'effects', title: 'Light & Emphasis（光影与强调）', blurb: '为画面加装品牌画框、扫光、聚光唤醒、暗场反转与 HUD 锁定等质感包装层。' },
  { key: 'outro', title: 'Outro（发布会收场）', blurb: '收束全片，把界面要素、颗粒或对话框坍缩成简洁有力的品牌 Logo 与 CTA 落版。' },
];

// Curated visual hints + concrete real-world prompts for all Opening cards & flagship recipes
const CURATED = {
  'brand-ink-open': {
    tone: '浅米纸墨 · 极简字标',
    pick: '先立名号再进产品，安静有质感，落定后完整静止 1 秒',
    next: 'spotlight-hero-card / card-stack',
    prompt: '用 brand-ink-open 做一个 3.5 秒开场：暖白纸底画铜金十字准星，逐字压印产品名「FlowPilot」，下方打字机打出「AUTOMATE EVERY WORKFLOW」，停满 1 秒后上浮淡出接下一镜。',
    exampleProps: { title: 'FlowPilot', subtitle: 'AUTOMATE EVERY WORKFLOW', accentColor: '#285444' },
  },
  'crane-rise-reveal': {
    tone: '浅灰面板 · 细节→全局',
    pick: '先看一行真实指标特写，升降臂拉起露出整面控制台',
    next: 'cursor-flyover / chart-live-moves',
    prompt: '用 crane-rise-reveal 做一个 5.5 秒定场开场：先特写产品任务列表的一行数据，相机平稳拉升后退，展开整面实时控制台与顶部总计数值「48,210」。',
    exampleProps: { title: 'Render Queue', subtitle: 'From one row to the full operations wall', accentColor: '#1f6feb' },
  },
  'dataviz-landscape-open': {
    tone: '暗绿夜幕 · 数据地景',
    pick: '宏观抽象开场，多条发光数据流汇入主干线，配一句产品主张',
    next: 'orbit-ring-title-open / spotlight-hero-card',
    prompt: '用 dataviz-landscape-open 做一个 6 秒抽象开场：深黑夜景中多条翠绿数据支流向前汇聚，主标落「Every shot, one film.」，适合作为 AI 或数据平台的宏大序幕。',
    exampleProps: { title: 'Every shot, one film.', subtitle: 'DATA-DRIVEN PIPELINE', accentColor: '#9ee85a' },
  },
  'fracture': {
    tone: '深蓝夜场 · 3D 碎裂聚合',
    pick: '开场炸裂感：5×5 碎片聚成产品海报后再次旋转飞散，卡重音 BGM',
    next: 'text-as-mask / card-flock-tumble',
    prompt: '用 fracture 做一个 5.2 秒高能开场：25 块 3D 碎片聚合成主视觉卡片，停 1 秒亮出产品名「Nexus Studio」后再次旋散退场，切入正文。',
    exampleProps: { title: 'Nexus Studio', subtitle: 'INTRODUCING', accentColor: '#60a5fa' },
  },
  'icon-field-colorize': {
    tone: '暗底→暖橙爆彩 · 图标宇宙',
    pick: '先铺满灰阶能力/集成图标阵，再一瞬间横扫点亮全屏品牌色',
    next: 'integration-hub-map / card-stack',
    prompt: '用 icon-field-colorize 做一个 5.7 秒生态开场：百余枚工具图标依次浮现铺满屏幕，随后品牌暖橙色带自上而下瞬间翻亮全场，弹出「Every tool, one place.」。',
    exampleProps: { title: 'Every tool, one place.', subtitle: '120+ INTEGRATIONS', accentColor: '#f97316' },
  },
  'letterspace-materialize': {
    tone: '深色氛围 · 宽字距描画',
    pick: '极安静仪式感：大字距细骨架品牌词连续手写式显影',
    next: 'paper-title-card / brand-frame-snap',
    prompt: '用 letterspace-materialize 做一个 3.7 秒品牌片头：暗场微光背景下，细骨架字标「shotcraft」全字母同步连笔生长结晶并稳态静置。',
    exampleProps: { title: 'shotcraft', subtitle: 'PRECISION MOTION SYSTEM', accentColor: '#d3923c' },
  },
  'magician-card-flourish': {
    tone: '午夜蓝暗场 · 星芒飞牌',
    pick: '单张主角海报从蓝色星芒里旋转飞出硬定格，右侧逐行揭开文案',
    next: 'spotlight-hero-card / card-flip-reveal',
    prompt: '用 magician-card-flourish 做一个 5.2 秒产品揭晓：星芒闪现后核心产品卡高速自旋飞至左侧定格并扫光，右侧依次揭示标题「Launch Film」与核心卖点。',
    exampleProps: { title: 'Launch Film', subtitle: 'Cinematic product videos crafted in seconds', accentColor: '#3b82f6' },
  },
  'orbit-ring-title-open': {
    tone: '深墨绿 · 8 卡公转 + 荧光标',
    pick: '展示“我们有一整套场景/模板”，8 张活画面环绕居中标题公转',
    next: 'card-stack / carousel-3d',
    prompt: '用 orbit-ring-title-open 做一个 5 秒矩阵开场：8 张暗色界面卡片在椭圆形轨道匀速公转，居中落定大字「让每个想法成片」，关键词亮荧光绿马克块。',
    exampleProps: { title: '让每个想法成片', subtitle: '8 WORKFLOWS READY TO RUN', accentColor: '#a3e635' },
  },
  'spotlight-hero-card': {
    tone: '剧场暗光 · 聚光单卡主角',
    pick: '剧场关灯，一束钨丝聚光灯扫过页面锁定一张核心功能卡并推近描边',
    next: 'card-stack / cursor-flyover',
    prompt: '用 spotlight-hero-card 做一个 5.7 秒主角镜：暗场聚光灯游走锁定中间卡片，相机斜侧推进，卡片弹起悬浮并被香槟金光束绕边扫描两圈后贴回原位。',
    exampleProps: { title: 'Confidence-routed Cascade', subtitle: 'Your core feature, in spotlight.', accentColor: '#e5a95e' },
  },
  'stroke-segment-build': {
    tone: '极简底 · 断笔悬念拼字',
    pick: '吊足悬念：十几段笔画乱序点亮，最后半秒才拼出完整品牌词或大数字',
    next: 'axis-rescale-shock / crash-zoom-punch',
    prompt: '用 stroke-segment-build 做一个 5.5 秒悬念开场：打散的几何笔画逐段乱序点亮，在 3.5 秒处聚合成完整产品名或核心数字「10×」并稳态停留 2 秒。',
    exampleProps: { title: '10× FASTER', subtitle: 'BUILT FOR SPEED', accentColor: '#285444' },
  },
  'text-as-mask': {
    tone: '瓷白→暗场 · 大字门框穿透',
    pick: '口号与界面二合一：巨型大字里透出产品面板，结尾猛冲进大字接管全屏',
    next: 'cursor-flyover / chart-live-moves',
    prompt: '用 text-as-mask 做一个 5.5 秒转入开场：白底巨字「SCALE」内部透出实时滚动的深色监控面板，结尾镜头突然冲入字母内部让控制台界面接管全屏。',
    exampleProps: { title: 'SCALE', subtitle: 'From one prompt to production', accentColor: '#1f6feb' },
  },
  'card-stack': {
    tone: '清透浅灰 · 一摞变扇面',
    pick: '展示 5–9 个模板/特性/插件：从底部快速叠成一摞，再一键摊成扇面并抽出中心主角卡',
    next: 'outro-group-photo-launch / input-morph-assemble',
    prompt: '用 card-stack 做一个 5 秒特性展示：7 张核心功能卡片从底部依次弹簧弹入叠成一摞，随后整摞一次性展成扇面并抽出居中主打卡片，顶部落版总标题。',
    exampleProps: { title: 'Start from a recipe.', subtitle: 'Everything ready out of the box', accentColor: '#2563eb' },
  },
  'axis-rescale-shock': {
    tone: '米白图表 · 数值冲顶爆表',
    pick: '演活增长：折线顶破 100k 天花板，触发 Y 轴紧急重标到 400k',
    next: 'outro-group-photo-launch',
    prompt: '用 axis-rescale-shock 做一个 5.6 秒增长高光：月活曲线飙升并冲破 100k 顶线撞向右上角数字，停半拍后 Y 轴瞬间扩尺至 400k，弹出「▲ 372% vs Nov」标签。',
    exampleProps: { title: 'Monthly Active Renders', subtitle: 'FY2026 GROWTH', accentColor: '#c2410c' },
  },
  'outro-group-photo-launch': {
    tone: '暖纸底 · 全员碎片合影收场',
    pick: '全片出现过的页面/卡片轻盈飘浮绕边，正中定格主 Logo 与 Slogan',
    next: '片尾定格收束',
    prompt: '用 outro-group-photo-launch 做一个 4.8 秒发布会式收场：过往镜头里的产品卡片环绕四周作为纪念底框，正中压印 Logo 与网站域名并静止 hold 住收尾。',
    exampleProps: { title: 'Video Shotcraft', subtitle: 'PROMPT → SCRIPT → FILM', accentColor: '#285444' },
  },
};

function escCell(text) {
  return String(text ?? '').replace(/\|/g, '\\|').replace(/\n+/g, ' ').trim();
}

function shortText(text, maxLen = 46) {
  const s = escCell(text).replace(/["""]/g, '');
  return s.length > maxLen ? `${s.slice(0, maxLen - 1)}…` : s;
}

function cleanEnergy(energy) {
  const s = escCell(energy);
  const idx = s.indexOf('（');
  return idx > 0 ? s.slice(0, idx) : s;
}

function buildSmartPrompt(card, style, secs) {
  if (CURATED[style.key]) return CURATED[style.key].prompt;
  const desc = style.description || card.summary;
  const use = style.use || card.use;
  const cat = card.category;
  const shortUse = shortText(use, 28);
  switch (cat) {
    case 'typography':
      return `用 \`${style.key}\` 做一个 ${secs} 秒文字镜头：围绕「${shortUse}」，主标题写「让团队效率翻倍」，副标点出核心数据或行动呼吁。`;
    case 'ui-entrance':
      return `用 \`${style.key}\` 做一个 ${secs} 秒界面入场：用于「${shortUse}」，按画面动线依次亮出产品核心模块与标题标注。`;
    case 'camera':
      return `用 \`${style.key}\` 做一个 ${secs} 秒运镜段落：适合「${shortUse}」，在产品画面上完成推拉或环绕聚焦，突出指定区域。`;
    case 'data':
      return `用 \`${style.key}\` 做一个 ${secs} 秒数据镜头：针对「${shortUse}」，传入业务指标标题与对比数值，突出数值跃迁瞬间。`;
    case 'interaction':
      return `用 \`${style.key}\` 做一个 ${secs} 秒交互演示：围绕「${shortUse}」，真实还原输入、勾选或拨动参数后的界面即时反馈。`;
    case 'transition':
      return `用 \`${style.key}\` 做一个 ${secs} 秒转场镜头：承接上一镜并在中段完成画面切换（${shortText(desc, 34)}），自然过渡到新章节。`;
    case 'rhythm':
      return `用 \`${style.key}\` 做一个 ${secs} 秒卡拍节奏段：用于「${shortUse}」，配合 BGM 节拍高频切换短句或画面焦点并稳态收住。`;
    case 'effects':
      return `用 \`${style.key}\` 做一个 ${secs} 秒视觉包装：围绕「${shortUse}」，给核心页面/卡片加上光影或品牌画框强化层次。`;
    case 'outro':
      return `用 \`${style.key}\` 做一个 ${secs} 秒收场落版：用于「${shortUse}」，收束前序界面元素并在中央定格品牌 Logo 与行动口号。`;
    default:
      return `用 \`${style.key}\` 做一个 ${secs} 秒镜头（${shortUse}），设置主标题与品牌强调色后直接编译前置脚本。`;
  }
}

function buildExampleJson(card, style, secs) {
  const cur = CURATED[style.key];
  const props = cur?.exampleProps ?? {
    title: '你的产品主标题',
    subtitle: shortText(style.use || card.use, 36),
    accentColor: '#285444',
  };
  return JSON.stringify({
    card: card.name,
    style: style.key,
    durationSeconds: Number(secs),
    props,
  });
}

const byCategory = new Map(CATEGORIES.map((c) => [c.key, []]));
for (const card of lib.cards) {
  if (!byCategory.has(card.category)) byCategory.set(card.category, []);
  byCategory.get(card.category).push(card);
}

const totalCards = lib.cards.length;
const totalStyles = Object.keys(durations).length;

// Verify all 150 preview files exist
for (const card of lib.cards) {
  for (const style of card.styles) {
    const imgPath = path.join(ROOT, 'assets/card-previews', `${style.key}.jpg`);
    if (!fs.existsSync(imgPath)) {
      throw new Error(`Missing preview image for style: ${style.key} at ${imgPath}`);
    }
  }
}

const lines = [];
lines.push(`# ${totalCards} 张动效配方卡 / ${totalStyles} 式可视化图鉴与提示词指南`);
lines.push('');
lines.push('> **怎么用最省力**：先在各分类顶部的「一眼视觉选型表」里按画面挑出你要的镜头，再复制下方对应提示词即可。`video-shotcraft` 会先编译出确定性的 `VideoPlan` 前置剪辑脚本，经你确认后再调用 Remotion / FFmpeg 双引擎渲染成片。');
lines.push('');
lines.push('---');
lines.push('');
lines.push('## 三套即用整片公式（直接整段复制开拍）');
lines.push('');
lines.push('| 成片目标 | 时长 | 推荐镜头串（开场 → 主体 → 高潮/收场） | 直接复制这句话对 AI 说 |');
lines.push('|---|:---:|---|---|');
lines.push('| **极简产品宣传片** | `15s` | `brand-ink-open` → `spotlight-hero-card` → `card-stack` | `用 brand-ink-open 开场，再用 spotlight-hero-card 聚焦核心功能，最后用 card-stack 展示 7 个特色模块，给【产品名】做一条 15 秒宣传片。` |');
lines.push('| **数据与增长发布片** | `25s` | `crane-rise-reveal` → `cursor-flyover` → `axis-rescale-shock` → `outro-group-photo-launch` | `用 crane-rise-reveal 从控制台单行拉起开场，接 cursor-flyover 巡航四个功能区，用 axis-rescale-shock 演活增长爆表，最后 outro-group-photo-launch 合影收尾。` |');
lines.push('| **高能品牌快剪** | `20s` | `text-as-mask` → `beat-step-list-theme-cycle` → `card-flock-tumble` → `input-morph-assemble` | `用 text-as-mask 大字透出界面开场，接 beat-step-list-theme-cycle 踩鼓点切换气质词，然后 card-flock-tumble 翻飞爆裂出 Slogan，最后 input-morph-assemble 收束成 Logo。` |');
lines.push('');
lines.push('---');
lines.push('');
lines.push('## 10 大功能分类直达');
lines.push('');
lines.push('| 分类 | 卡 / 式 | 解决什么问题 |');
lines.push('|---|:---:|---|');
for (const cat of CATEGORIES) {
  const cards = byCategory.get(cat.key) ?? [];
  const styleCount = cards.reduce((sum, c) => sum + c.styles.length, 0);
  lines.push(`| [**${cat.title}**](#${cat.key}) | ${cards.length} 卡 / ${styleCount} 式 | ${cat.blurb} |`);
}
lines.push('');
lines.push('---');
lines.push('');

for (const cat of CATEGORIES) {
  const cards = (byCategory.get(cat.key) ?? []).slice().sort((a, b) => a.name.localeCompare(b.name));
  const styleCount = cards.reduce((sum, c) => sum + c.styles.length, 0);

  lines.push(`<a id="${cat.key}"></a>`);
  lines.push(`## ${cat.title}`);
  lines.push('');
  lines.push(`> ${cat.blurb}（共 **${cards.length} 张卡 / ${styleCount} 个样式**）`);
  lines.push('');

  // Visual quick-pick matrix at top of every category
  lines.push(`### ${cat.key} 一眼视觉选型表`);
  lines.push('');
  lines.push('| 动效样式（点击看提示词） | 四格过程预览（起势 → 展开 → 高潮 → 落定） | 画面定位与适用场景 | 时长 · 能量 |');
  lines.push('|---|---|---|:---:|');

  for (const card of cards) {
    for (const style of card.styles) {
      const frames = durations[style.key] ?? 150;
      const secs = (frames / 30).toFixed(1);
      const cur = CURATED[style.key];
      const badge = card.styles.length > 1 ? `<br><sub>所属卡：\`${card.name}\`</sub>` : '';
      const pick = cur
        ? `**${cur.tone}**<br>${cur.pick}`
        : `${shortText(style.use || card.use, 44)}`;
      const energy = cleanEnergy(card.energy);
      lines.push(
        `| [\`${style.key}\`](#style-${style.key})${badge} | <img src="../assets/card-previews/${style.key}.jpg" width="440" alt="${style.key} 4格过程预览"> | ${pick} | \`${secs}s\`<br>${energy} |`
      );
    }
  }
  lines.push('');

  // Detailed cards
  for (const card of cards) {
    lines.push(`<a id="card-${card.name}"></a>`);
    if (card.styles.length === 1) {
      const style = card.styles[0];
      const frames = durations[style.key] ?? 150;
      const secs = (frames / 30).toFixed(1);
      const cur = CURATED[style.key];

      lines.push(`<a id="style-${style.key}"></a>`);
      lines.push(`### \`${card.name}\``);
      lines.push('');
      lines.push(`![${style.key} 4格过程预览](../assets/card-previews/${style.key}.jpg)`);
      lines.push('');
      lines.push(`- **默认时长 / 能量**：\`${secs}s\`（${frames}f @ 30fps） · ${escCell(card.energy)}`);
      lines.push(`- **画面怎么演**：${escCell(style.description || card.summary)}`);
      lines.push(`- **什么时候选它**：${escCell(style.use || card.use)}`);
      if (cur?.next) lines.push(`- **推荐接棒下一镜**：\`${cur.next}\``);
      lines.push(`- **实战提示词示例**（可直接复制改字）：`);
      lines.push(`  > ${buildSmartPrompt(card, style, secs)}`);
      lines.push('');
      lines.push('<details>');
      lines.push(`<summary>展开 <code>${style.key}</code> JSON 片段与底层节奏参数</summary>`);
      lines.push('');
      lines.push('```json');
      lines.push(buildExampleJson(card, style, secs));
      lines.push('```');
      lines.push('');
      if (card.duration) lines.push(`- **时序参考**：${escCell(card.duration)}`);
      if (card.intention) lines.push(`- **导演意图**：${escCell(card.intention)}`);
      lines.push('');
      lines.push('</details>');
      lines.push('');
    } else {
      lines.push(`### \`${card.name}\`（含 ${card.styles.length} 个变体样式）`);
      lines.push('');
      lines.push(`- **家族共性**：${escCell(card.summary)}`);
      lines.push(`- **适用场景**：${escCell(card.use)} · **能量**：${escCell(card.energy)}`);
      lines.push('');
      for (const style of card.styles) {
        const frames = durations[style.key] ?? 150;
        const secs = (frames / 30).toFixed(1);
        lines.push(`<a id="style-${style.key}"></a>`);
        lines.push(`#### 变体 \`${style.key}\``);
        lines.push('');
        lines.push(`![${style.key} 4格过程预览](../assets/card-previews/${style.key}.jpg)`);
        lines.push('');
        lines.push(`- **默认时长**：\`${secs}s\`（${frames}f @ 30fps）`);
        lines.push(`- **动作亮点**：${escCell(style.description)}`);
        if (style.use) lines.push(`- **优先场景**：${escCell(style.use)}`);
        lines.push(`- **实战提示词示例**：`);
        lines.push(`  > ${buildSmartPrompt(card, style, secs)}`);
        lines.push('');
        lines.push('<details>');
        lines.push(`<summary>展开 <code>${style.key}</code> JSON 片段</summary>`);
        lines.push('');
        lines.push('```json');
        lines.push(buildExampleJson(card, style, secs));
        lines.push('```');
        lines.push('');
        lines.push('</details>');
        lines.push('');
      }
    }
  }

  lines.push('[↑ 返回目录](#10-大功能分类直达)');
  lines.push('');
  lines.push('---');
  lines.push('');
}

const outPath = path.join(ROOT, 'docs/shot-prompts.md');
fs.writeFileSync(outPath, `${lines.join('\n')}\n`, 'utf8');
console.log(`Generated ${outPath}: ${lines.length} lines, ${totalCards} cards, ${totalStyles} styles.`);
