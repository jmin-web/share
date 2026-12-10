# Visual & Editorial Design Specification (`DESIGN.md`)

> 本文件提煉自日式高階編輯旅遊網站之視覺語言與排版工藝，僅保留其**色彩系統、字體階層、留白比例、不對稱佈局骨架與微互動細節**，作為本專案（不複製任何原站品牌文字與圖片）的實作設計規範。

---

## 1. 色彩系統（Color System）

整體採用**溫潤和紙大地色調（Warm Parchment / Washi Neutral）**作為畫布基底，搭配**深森林墨綠（Deep Forest Green）**作為結構主色，並以**朱紅赤陶（Vermilion Terracotta）**作為極克制的焦點強調色，營造低飽和、高質感的博物館／雜誌編輯氛圍。

### 核心色票（Core Palette）

| 角色（Token） | 色碼（Hex） | 用途與使用比例 |
| :--- | :--- | :--- |
| `--color-bg-canvas` | `#ECE3D1` | 全站主背景（暖米色和紙畫布），佔視覺面積約 65%–70% |
| `--color-surface-card` | `#FFFBED` | 主要內容卡片、行程紙卡底色（極淡暖象牙白），柔和浮出於 `#ECE3D1` 之上 |
| `--color-surface-elevated` | `#FFF8DF` | 次要強調區塊、標籤底或 hover 提亮表面 |
| `--color-surface-pure` | `#FFFFFF` | 圖例白框、高反差資訊標籤、深色背景上的反白文字 |
| `--color-primary` | `#204637` | 品牌結構主色（深苔蘚綠）：書籤式日次標籤、地圖高亮區、導覽文字與主按鈕 |
| `--color-accent` | `#E95A47` | 強調點綴色（朱紅）：時間軸重點路段、重要提示數字、微互動焦點（佔比 < 5%） |

### 文字與中性階（Ink & Hairline Neutrals）

| 角色（Token） | 色碼（Hex） | 用途 |
| :--- | :--- | :--- |
| `--color-ink-strong` | `#000000` | 最高權重章節大標（2×2 漢字標題、直排小標） |
| `--color-ink-primary` | `#37322E` | 主要標題與長文內文（暖炭黑，避免純黑在米色底上過於刺眼） |
| `--color-ink-body` | `#333333` | 一般 UI 內文與介面元素 |
| `--color-ink-muted` | `#858585` | 次要說明、時間戳、輔助註記 |
| `--color-ink-subtle` | `#979797` | 語系切換分隔線 `/`、非活躍狀態文字 |
| `--color-border-hairline` | `#A29891` | 1px 精緻細線分隔、卡片邊界、地圖輪廓線 |

### 輔助分類色票（Semantic / Region Tags）
用於多主題卡片、分區路線或天數分類，皆控制在低明度、自然礦物彩度：

- 礦物赭黃：`#A6913F`
- 鼠尾草綠：`#557B52`
- 青灰礦藍：`#598284`
- 陶土暖棕：`#BA7D4B`
- 煙燻紫灰：`#7A6092`

---

## 2. 字體階層與留白比例（Typography & Whitespace）

### 字型配對策略（Font Pairing）
透過**高反差古典襯線體（Display Serif）**與**帶人文溫度的圓潤無襯線／古風體（Editorial Body）**搭配，並以**西文襯線體（`Fraunces`）**處理英文眉標與大尺寸數字（如天數 `1`, `2`, `3`）：

- **中文標題（Display）**：高對比明體／襯線體（原站使用 `秀英初号明朝`，Web 實作可對應 `Noto Serif TC` / `Shippori Mincho`）
- **中文內文（Body）**：帶微古風與高可讀性字體（原站使用 `Shippori Antique`，若專案規範純無襯線可對應 `Noto Sans TC` 搭配寬字距）
- **英文眉標與數字（Latin Display / Numerals）**：`Fraunces`（Light `300` 用於大數字、Regular `400` 用於全大寫英文眉標）
- **英文輔助內文（Latin Body）**：`Cabin`（Clean Humanist Sans）

### 字級階層表（Type Scale）

| 層級 | 用途 | 字級 | 字重 | 行高（Line-Height） | 字距（Letter-Spacing） | 書寫方向 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Section Title** | 章節主標題（常採 2×2 方陣排版） | `40px` | `700` | `54px` (`1.35`) | `1.6px` (`0.04em`) | 橫排置中 |
| **Day Numeral** | 卡片書籤內大型數字 | `36px` | `300` | `44.3px` (`1.23`) | `normal` | 橫排 |
| **Editorial Vertical H2** | 引言區直排主視覺標題 | `35px` | `700` | `35.35px` (`1.01`) | `5.25px` (`0.15em`) | `vertical-rl` |
| **Sub-Section Vertical H3** | 側邊功能小標 | `32px` | `700` | `32.3px` (`1.01`) | `9.6px` (`0.30em`) | `vertical-rl` |
| **English Lead** | 英文引導宣言 | `27px` | `400` | `44px` (`1.63`) | `-0.27px` (`-0.01em`) | 橫排 |
| **Card Heading H3** | 行程卡片標題 | `26px` | `700` | `42.1px` (`1.62`) | `normal` | 橫排 |
| **Access / Group H3** | 分組摺疊標題 | `24px` | `700` | `38.4px` (`1.60`) | `normal` | 橫排 |
| **Section Eyebrow** | 英文全大寫分類眉標 | `19px` | `400` | `24.1px` (`1.27`) | `0.06em`–`0.12em` | 橫排 |
| **Editorial Body** | 主要敘事段落 | `18px` | `600` | `39.96px` (`2.22`) | `2.34px` (`0.13em`) | 橫排 |
| **UI / Nav Label** | 側邊直排選單、語系切換 | `16px` | `400` | `16.16px` (`1.01`) | `0.05em` | 橫排／`vertical-rl` |

> **精緻感關鍵參數**：長文內文刻意採用 **`line-height: 2.0–2.22`** 與 **`letter-spacing: 0.10em–0.13em`**，搭配較窄的單欄寬度（約 22–28 個中文字寬），讓文字像書籍內頁一樣「呼吸」。

### 留白比例與版面節奏（Whitespace & Rhythm）

- **呼吸感留白佔比**：全頁有效留白（含純色畫布、雲霧漸層過渡與欄位間距）約佔 **40%–55%**，絕不將內容塞滿螢幕邊緣。
- **主容器寬度與邊距**：
  - 桌機視窗 `1920px` 下，主內容區寬度控制在 `1080px–1200px`（約佔視窗 `56%–64%`），左右自然留出大面積緩衝；寬版圖文區最大至 `1644px`（含左右 `50px` padding）。
  - 右側保留約 `60px–80px` 專屬安全區給固定式直排導覽軌道（Fixed Vertical Rail），避免與主內容重疊。
- **章節垂直節奏**：
  - 首屏（Hero）高度超越單一視窗（約 `1.8×` 視窗高度，如 `1980px`），讓視覺插畫／攝影透過底部的**霧化羽化漸層（Soft Mist Fade to `#ECE3D1`）**無縫融入下一個純色章節，不使用生硬的水平線切斷。
  - 各章節頂部保留 `100px–160px` 留白緩衝，卡片之間垂直間距為 `48px–64px`。

---

## 3. 首屏不對稱佈局與關鍵版型骨架（Asymmetric Layout Architecture）

### A. 首屏四象限不對稱構成（Asymmetric Hero Composition）

首屏拋棄傳統「頂部橫向導覽列 + 置中按鈕」的套版結構，改以**空氣感四點錨定法**建構景深與不對稱張力：

1. **左上錨點（Top-Left Tagline）**：距頂與距左約 `4%–5%`，置放極簡雙行引言（`18px`、`#204637`、`letter-spacing: 2.16px`），建立閱讀起點。
2. **右上固定軌道（Fixed Right-Edge Rail）**：
   - 頂部放置極簡文字語系切換（`A / B`，`16px`）。
   - 下方置放**三條細長垂直線（Vertical 3-Line Hamburger）**搭配 `vertical-rl` 直排選單文字，全程 `position: fixed` 懸浮於右側邊緣，將頂部視覺空間完全釋放給主畫面。
3. **中上視覺重心（Offset Centerpiece Title）**：位於視窗上方約 `20%–35%` 處，主標題壓在天際線／留白與下方風景交界處，形成「文字浮於遠山之上」的前後景疊加感。
4. **左下偏軸直排導讀（Lower-Left Vertical Editorial Block）**：在視窗中下方偏左（約 `left: 23%–38%`、`top: 54%–78%`），以由右至左排列的 **5–6 欄直排短句**與一欄極小附註，與畫面左下角的人物／焦點景物形成視覺對話，右側則刻意留出大片風景負空間（Negative Space），完成黃金不對稱平衡。

### B. 編輯引言區：不對稱三欄法（Editorial Intro Grid）

- **左欄（約 12% 寬，左邊距 ~11%）**：直排大型章節宣言（`35px`, `vertical-rl`），形成強烈視覺垂直軸。
- **中欄（約 30% 寬）**：高行高、寬字距的敘事段落（`18px`, `line-height: 2.22`），與左欄頂部錯開 `100px+` 的高低落差（Staggered Baseline）。
- **右欄（約 36% 寬）**：極簡單色細線輪廓地圖（SVG），僅將核心區域填滿 `#204637`，並搭配 1–2 個直角矩形標籤（深綠底白字 + 純白底黑字）。

### C. 行程／日次卡片（Bookmark-Tab Editorial Card）

- **卡片本體**：底色 `#FFFBED`，銳利建築感圓角（`0px–4px`），幾乎不使用厚重陰影，改靠與背景插畫／米色畫布的明度差建立層次。
- **破格書籤標籤（Overhanging Top-Left Ribbon）**：深綠 `#204637` 垂直長條（約 `64px × 104px`），**向上凸出卡片頂部邊緣約 `16px–20px`**，內置細小英文 `DAY` 與大尺寸 `36px` Light 襯線數字（`#FFFBED`）。
- **右上圓形徽章**：細線圓框標示總耗時／距離。
- **不對稱雙欄內容**：左側約 `38%` 放置無圓角 16:9 實景照；右側約 `62%` 上半為兩行精煉導讀，下半為**橫向圓形節點時間軸**（圓形縮圖節點 + 1px 水平連線，其中關鍵移動／體驗段以朱紅 `#E95A47` 標亮連線與文字）。

---

## 4. 捲動與按鈕微互動細節（Scroll & Button Micro-Interactions）

全站動態語言強調**「墨韻緩停（Organic Deceleration）」**——絕不使用生硬彈跳（Bounce）或線性移動，而是統一採用極致柔順的減速曲線。

### 核心緩動曲線（Easing Tokens）

```css
:root {
  --ease-editorial: cubic-bezier(0.4, 0.4, 0, 1);       /* 全站標準：快入極緩停 */
  --ease-cinematic: cubic-bezier(0.14, 0.25, 0.25, 1);  /* 首屏長時段進場用 */
}
```

### A. 捲動顯現微互動（Scroll-Triggered Reveals）

1. **水墨失焦浮現（Soft Blur-to-Focus Reveal）**：
   - 初始狀態：`opacity: 0; filter: blur(4px);`
   - 進入視窗（IntersectionObserver）：`opacity: 1; filter: blur(0);`
   - 節奏：`transition-duration: 1000ms;` 搭配 **`100ms / 200ms / 300ms / 400ms`** 的序列延遲（Stagger），模擬墨跡暈開、視線對焦的詩意感。
2. **輕微水平滑入（Gentle Horizontal Drift）**：
   - 初始狀態：`opacity: 0; translate: -20px 0;`
   - 進入視窗：`opacity: 1; translate: 0 0;`（`1000ms`, `delay: 100ms`）。
3. **首屏分層編舞（Hero Entrance Choreography）**：
   - 背景景物、主標題、直排導讀與側邊導覽依序以 `1.0s–2.0s` 慢速浮現，進場延遲分佈於 `0.1s` 至 `3.1s` 之間，創造如翻開精裝畫冊般的儀式感。

### B. 按鈕與導覽微互動（Button & Hover Micro-Interactions）

1. **雙層遮罩文字上捲（Vertical Kinetic Text Roll-Up）**：
   - 按鈕內置兩層相同文字（`overflow: hidden` 容器內上下排列）。
   - **Hover 時**：原文字向上位移淡出 `translate: 0 -26px; opacity: 0;`，底層副本文字同步滑入定位 `translate: 0 0; opacity: 1;`（`300ms var(--ease-editorial)`）。
2. **微位移圖示替換（Diagonal / Micro-Shift Icon Swap）**：
   - 箭頭或外連圖示於 Hover 時向右上偏移並淡出（`translate: 2px -2px; opacity: 0; duration: 300ms`），第二枚圖示以 `300ms` 延遲從原位浮現（`opacity: 1; translate: 0 0`），製造「箭頭射出再重生」的精緻觸感。
3. **直排選單逐字漣漪（Staggered Vertical Character Cascade）**：
   - 右側固定選單按鈕在 Hover 時，靜態標籤先於 `100ms` 內快速淡出，緊接著每個直排漢字獨立以 `50ms` 間隔（`150ms → 200ms → 250ms → 300ms`，每字 `300ms`）依序點亮浮現。
4. **卡片圖片微縮放（Subtle Media Scale）**：
   - 卡片容器 Hover 時，內部圖片於 `overflow: hidden` 框內緩慢放大至 `scale: 1.05`（`300ms–500ms var(--ease-editorial)`），卡片外框本身維持穩重不亂跳。
5. **極簡文字連結淡化（Ghost Opacity Dimming）**：
   - 次要導覽與純文字連結不加底色背景，Hover 時僅將透明度平滑降至 `opacity: 0.3`（`300ms`），維持版面純淨度。

---

## 5. 快速實作參考（CSS Tokens & Reusable Snippets）

```css
:root {
  /* Palette */
  --bg-canvas: #ECE3D1;
  --surface-card: #FFFBED;
  --surface-warm: #FFF8DF;
  --primary: #204637;
  --accent: #E95A47;
  --ink-strong: #000000;
  --ink-primary: #37322E;
  --ink-muted: #858585;
  --hairline: #A29891;

  /* Motion */
  --ease-editorial: cubic-bezier(0.4, 0.4, 0, 1);
  --dur-fast: 300ms;
  --dur-slow: 1000ms;
}

/* 1. 水墨失焦捲動浮現 */
.reveal-blur {
  opacity: 0;
  filter: blur(4px);
  transition: opacity var(--dur-slow) var(--ease-editorial),
              filter var(--dur-slow) var(--ease-editorial);
}
.reveal-blur.is-visible {
  opacity: 1;
  filter: blur(0);
}

/* 2. 雙層文字上捲按鈕 */
.btn-kinetic {
  position: relative;
  display: inline-flex;
  align-items: center;
  overflow: hidden;
}
.btn-kinetic .label-primary,
.btn-kinetic .label-clone {
  transition: transform var(--dur-fast) var(--ease-editorial),
              opacity var(--dur-fast) var(--ease-editorial);
}
.btn-kinetic .label-clone {
  position: absolute;
  inset: 0;
  transform: translateY(26px);
  opacity: 0;
}
.btn-kinetic:hover .label-primary {
  transform: translateY(-26px);
  opacity: 0;
}
.btn-kinetic:hover .label-clone {
  transform: translateY(0);
  opacity: 1;
}

/* 3. 書籤式凸出日次標籤卡片 */
.editorial-card {
  position: relative;
  background: var(--surface-card);
  border-radius: 2px;
}
.editorial-card__ribbon {
  position: absolute;
  top: -18px;
  left: 28px;
  width: 64px;
  padding: 14px 0 18px;
  background: var(--primary);
  color: var(--surface-card);
  text-align: center;
}
```
