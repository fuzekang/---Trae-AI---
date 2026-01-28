Figma 作为现代产品设计和协作的核心平台，已经极大地改善了设计师与开发者的工作流。然而，从设计理念到最终的、可交互的产品界面，中间仍然存在着信息损耗和大量重复性工作。模型上下文协议（MCP）的出现，为解决这一难题提供了一种富有前景的解决思路。它虽然还不能完全替代传统流程，但已经能在很大程度上提升特定环节的效率。

Trae 作为一个强大的 AI 编程助手，通过集成 MCP，能够与 Figma 进行深度“对话”，辅助设计师的创意更顺畅地流转到开发者的代码中，探索一条从“AI 生成设计”到“设计驱动开发”的半自动化、智能化链路。本文将深入探讨两种核心场景：

*   **AI 助你生成 Figma 设计稿**：探索如何通过自然语言或现有网页，借助 `Talk to Figma` 和 `HTML to Design` 等 MCP 工具，在 Figma 中自动化地创建和迭代设计。
*   **AI 助你从设计稿生成代码**：介绍如何利用社区和官方的 MCP 方案，将 Figma 设计稿中的精确信息转化为可用的前端代码，成为开发者的得力助手。

***

## 动动嘴，让 AI 帮你搞定设计：Talk to Figma

想象一下，你只需要用自然语言描述你的想法，AI 就能在 Figma 中为你实时绘制出对应的设计。这正是社区开源项目 **[Talk to Figma MCP](https://github.com/sonnylazuardi/cursor-talk-to-figma-mcp)** 所实现的功能。它允许 Trae 像一个初级设计师一样，听懂你的指令，并直接在 Figma 画布上进行操作。

### 核心功能

`Talk to Figma` 提供了一套丰富的 MCP 工具集，让 Trae 具备了程序化操作 Figma 的能力：

*   **读取设计**: `get_document_info` (获取文档信息), `get_selection` (获取当前选中项), `read_my_design` (深度读取选中节点信息)。
*   **创建元素**: `create_rectangle` (创建矩形), `create_frame` (创建画框), `create_text` (创建文本)。
*   **修改元素**: `move_node` (移动), `resize_node` (调整尺寸), `set_fill_color` (设置填充色), `set_stroke_color` (设置描边)。
*   **高级操作**: 支持自动布局（Auto Layout）、组件（Component）创建与实例化、原型（Prototyping）连接等。

### 详细使用步骤

整个过程分为三大步：准备本地项目、安装并设置 Figma、在 Trae 中配置 MCP 服务。

**第一步：准备项目和环境**

**1. 拉取项目**：首先，我们需要将 `cursor-talk-to-figma-mcp` 的代码库克隆到本地。

```bash
git clone git@github.com:sonnylazuardi/cursor-talk-to-figma-mcp.git
```

请注意，项目中的 `src/cursor_mcp_plugin/manifest.json` 文件至关重要，我们稍后在 Figma 中导入插件时会用到它。


![image.png](https://p3-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/15a2855f55ef4baeabc9e4d97b95fd34~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=973&h=648&s=122122&e=png&b=191b1e)

**2. 安装 Bun**: `Talk to Figma` 项目使用 [Bun](https://bun.sh/) 作为 JavaScript 运行环境和包管理器。你需要先安装它。

```bash
curl -fsSL https://bun.sh/install | bash
```

如果你在安装过程中遇到任何问题，可以直接在 Trae 中提问，让 AI 帮你解决。


![image.png](https://p1-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/ff11b96ad6364c3096d9608fb2b7ba4e~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=649&h=752&s=109673&e=png&b=202227)

**3. 理解核心服务**：项目主要包含两个服务。

*   `bun socket`: 启动一个 WebSocket 服务，用于在 Figma 插件和 MCP 服务之间建立通信桥梁。启动后会显示如下所示，监听在 3055 端口。
    ![image.png](https://p6-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/3b0d9e7dbd174ced9a48d025163b01da~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=587&h=121&s=11646&e=png&b=181a1d)
*   `bunx cursor-talk-to-figma-mcp`: 启动实际的 MCP 服务。
    **请注意**：我们不需要手动执行 `bunx cursor-talk-to-figma-mcp` 命令。Trae 会根据配置文件自动为我们启动和管理这个服务。我们只需要理解它的作用即可。


**第二步：安装和设置 Figma 桌面端**

**1. 下载并安装 Figma**: 打开 [Figma 下载页面](https://www.figma.com/downloads/) ，根据你的操作系统下载并安装 Figma 桌面应用。

![image.png](https://p9-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/7176eb5f9d2547b89e356c9959991c07~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=2648&h=1570&s=878081&e=png&b=fdf8f8)

**2. 创建项目和页面**: 打开 Figma 桌面应用并登录。免费用户可以创建一个包含三个页面的项目。点击“+”号创建一个新项目，并进入项目，至少创建一个页面。


![image.png](https://p9-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/fa2fdc43715d4b50b3eb2c226da4dc6f~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=2048&h=1228&s=127268&e=png&b=fbfbfb)

**3. 导入本地插件**: 这是连接 Figma 和本地代码的关键一步。在你的项目页面中，按照下图在 `Plugins & widgets` 中打开 `Import from manifest...` 打开插件导入对话框。然后，选中我们第一步拉取的项目中的 `src/cursor_mcp_plugin/manifest.json` 文件。


![image.png](https://p3-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/e48d02bcfd394ff2a470833801baa225~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=1980&h=1776&s=202396&e=png&b=1e1e1e)

**第三步：连接 Figma 与 Trae**

**1. 在 Figma 中启动并连接插件**
导入插件后，在 Figma 中运行它。在弹出的 “Cursor Talk To Figma Plugin” 窗口中：

*   启用 “Use localhost” 选项。
*   点击 “Connect” 按钮。
*   连接成功后，插件会显示一个绿色的 “Connected to server in channel: \[一串随机字符]”。这个随机生成的频道 ID 是 Trae 连接到本次 Figma 会话的唯一凭证，**请复制并记下它**。

此外，这个窗口也提供了在 Trae 中所需的 MCP 配置信息。


![image.png](https://p6-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/94aec2cc7be349ebbc2cc76efd9df433~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=1750&h=1468&s=211027&e=png&b=202020)

**2. 在 Trae 中配置 MCP 服务**

回到 Trae，打开 MCP 服务管理界面。点击右上角的“+添加”，选择“手动配置”。将从 Figma 插件窗口中看到的 JSON 配置粘贴进去，并确认。

```json
{
  "mcpServers": {
    "TalkToFigma": {
      "command": "bunx",
      "args": [
        "cursor-talk-to-figma-mcp@latest"
      ]
    }
  }
}
```


![image.png](https://p3-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/ee3fd175dd684ee3bf9035bb044927af~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=675&h=855&s=86943&e=png&b=1a1b1f)

**3. 在 Trae 中连接指定频道**
一切准备就绪！现在，打开一个新的 Trae 会话窗口，输入指令来连接到指定的 Figma 频道，请将 `by06cjiq` 替换为你自己获取到的频道 ID：

> 链接到 Figma，频道 by06cjiq

当 Trae 调用 `TalkToFigma/join_channel` 工具并成功返回时，就代表 Trae 已经和你的 Figma 画布成功连接了！


![image.png](https://p6-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/eaf41ff377fb4aa79e114c4dd581e8e5~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=644&h=459&s=46834&e=png&b=24262c)

**故障排查**：如果在 Trae 中执行时提示 `bunx: command not found`，这通常意味着 Bun 的环境变量没有被正确加载。请确认 Bun 已成功安装，然后完全退出并重启 Trae 编辑器，再试一次。

### 案例：生成健康饮食 App

```markdown
你是一位资深的UI/UX设计专家，拥有超过10年的移动应用设计经验，专精于健康生活类应用的用户体验设计。你深谙用户心理学、视觉设计原理和移动端交互设计最佳实践。

## 设计任务
请设计一款以"健康饮食"为主题的移动应用原型图。

## 设计要求

### 核心功能模块
1. **营养记录** - 用户可以记录每日饮食摄入
2. **健康分析** - 提供营养成分分析和健康建议
3. **食谱推荐** - 基于用户偏好和健康目标推荐食谱
4. **目标管理** - 设定和追踪健康饮食目标
5. **社区互动** - 用户分享和交流健康饮食心得

### 设计原则
- **简洁直观**：界面清晰，操作流程简单易懂
- **视觉舒适**：采用温暖、自然的色彩搭配，体现健康理念
- **数据可视化**：用图表等方式直观展示营养数据和进度
- **个性化体验**：根据用户习惯和偏好定制界面和内容
- **激励机制**：通过成就系统和进度展示激励用户坚持

### 目标用户
- 关注健康饮食的年轻白领（25-40岁）
- 有减重或增肌需求的健身爱好者
- 需要饮食管理的慢性病患者
- 追求生活品质的中产阶级

### 设计输出要求
1. **主要页面设计**：首页、记录页、分析页、食谱页、个人中心
2. **关键交互流程**：用户注册/登录、添加饮食记录、查看分析报告
3. **视觉风格指南**：色彩方案、字体选择、图标风格、组件规范
4. **响应式考虑**：适配不同屏幕尺寸的移动设备

### 创新点建议
- 集成AI营养师功能，提供个性化建议
- 支持拍照识别食物和自动记录营养信息
- 结合可穿戴设备数据，提供更全面的健康分析
- 游戏化元素，让健康饮食变得有趣

请基于以上要求，运用你的专业知识和丰富经验，设计出既美观又实用的健康饮食App原型图。注重用户体验的每一个细节，确保设计能够真正帮助用户养成健康的饮食习惯。
```

将以上详细的提示词（Prompt）输入到 Trae 后，AI 便开始调用 `TalkToFigma` 的一系列工具，在 Figma 画布上逐步构建应用原型。

**生成过程：**

整个生成过程是全自动的，但可能因为设计复杂而耗时较长。AI 会像设计师一样思考，一步步创建框架、添加元素、调整样式。


![image.png](https://p3-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/9e9c39b930b7410b839e8d35d34675ce~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=665&h=922&s=136965&e=png&b=1e2024)

在长时间的生成任务中，可能会遇到单次思考的工具调用上限，此时 Trae 会提示你输入“继续”以便完成后续任务。


![image.png](https://p6-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/6de1b07cf0f140898a5bcf2600a9d222~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=672&h=538&s=57378&e=png&b=1d1f23)

这个健康饮食 App 的案例，生成两个主要页面大约花费了十几分钟，并消耗了 5 次 Claude 4 Sonnet 模型的调用额度。


![image.png](https://p6-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/ef285730d4f4435b8e7a33a4e4fbad6f~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=664&h=572&s=129992&e=png&b=17191c)

**迭代与优化：**

AI 完成的初版设计稿如下所示。虽然整体框架已经搭建完成，但在细节上，如对齐、背景色、图标文字等方面还存在一些不协调之处。


![image.png](https://p9-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/32e62c53104248769ff25ed718c2d153~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=871&h=886&s=76162&e=png&b=fbfbfb)

这正是 AI 协作的魅力所在。我们可以像和真人设计师沟通一样，通过截图和自然语言指出问题，让 AI 进行优化。例如，针对底部导航栏的布局问题，我们可以提出具体的修改意见。


![image.png](https://p1-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/b3b946fb4a7e44b7a306580bc7717646~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=658&h=707&s=83312&e=png&b=1c1e22)

经过几轮快速的迭代优化后，我们得到了一个相对协调的最终版本。


![image.png](https://p1-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/1c98e411184e4c358ef8874fb1b98058~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=817&h=878&s=73622&e=png&b=fbfbfb)

这个案例充分展示了 Trae 结合 `Talk to Figma` MCP 的强大能力：它能够完成从零开始创造复杂的设计，但是实现的效果还存在一些不协调之处。对生产级别来说，还不能达到预期的效果。好处是借助 AI 让从来没用过 Figma 的人可以也可快速的搭建出设计稿，然后通过截图和自然语言指出问题，让 AI 进行优化，或者直接在 Figma 中进行调整。

## 网页秒变设计稿：HTML to Design

另一个强大的设计生成工具是 **[HTML to Design](https://www.figma.com/community/plugin/1159123024924461424/html-to-design-by-divriots-import-websites-to-figma-designs-web-html-css)**。它原本是一个功能强大的 Figma 插件，支持通过 URL 或上传文件的方式将网页转换为高保真设计稿。随着 MCP 的流行，它也迅速增加了对 MCP 的支持。需要注意的是，这是一个商业版插件，新用户每月有 10 次免费使用额度。

接下来，我们将通过一个完整的案例，体验如何将 AI 生成的 HTML 页面，通过 `HTML to Design` 转换为精美的 Figma 设计。

### 第一步：使用 Trae 生成 HTML 原型

我们依然使用“健康饮食 App”的提示词，但这次，我们让 Trae 先为我们生成一个高质量的 HTML 页面原型。

![image.png](https://p9-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/2477dab96cf34c90bbed5988a3208921~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=663&h=1059&s=203487&e=png&b=1a1c20)

Trae 生成的 HTML 页面在视觉和结构上都表现得相当出色，为一个高保真的设计转换打下了坚实的基础。


![image.png](https://p3-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/23fc9c9f6d504b638b9557627281e890~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=1115&h=1228&s=578844&e=png&b=d6dde5)

### 第二步：安装并配置插件

**1. 安装插件**：访问 [HTML to Design 社区页面](https://www.figma.com/community/plugin/1159123024924461424/html-to-design-by-divriots-import-websites-to-figma-designs-web-html-css)，点击 “Try in...” 按钮，在你的 Figma 文件中安装并运行它。


![image.png](https://p1-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/c34d1dd3cb37438a9ac3d3dc1ad200f9~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=2216&h=1270&s=283130&e=png&b=2c2c2c)

**2. 配置 MCP**：在 Figma 中运行插件后，按照下图的步骤来获取 MCP 配置信息。

*   （1-3）在 Figma 中运行插件。
*   （4）切换到 `MCP` 选项卡。
*   （5）勾选 “Enable MCP endpoint”。
*   （6）点击 “How to configure your AI tool?”。


![image.png](https://p1-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/ef766dc7006e4d07a103a8749a28ff06~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=2708&h=1660&s=303964&e=png&b=fdfdfd)

在弹出的配置窗口中，切换到 “Other” 选项卡，复制第一个用于 SSE 的 URL。


![image.png](https://p1-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/6d4925da97c54cd79a41e8a343165391~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=782&h=740&s=89337&e=png&b=fcfcfc)

最后，在 Trae 的 MCP 服务管理中，通过“手动配置”添加该服务，JSON 结构如下：

```json
{
  "mcpServers": {
    "html.to.design": {
      "url": "粘贴你刚刚复制的 URL"
    }
  }
}
```


![image.png](https://p6-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/55c7d23638994fdf92035e526e23310b~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=673&h=882&s=86713&e=png&b=1a1b1f)

### 第三步：尝试通过 MCP 进行转换

配置完成后，我们让 Trae 将本地运行的 HTML 页面转换为 Figma 设计。


![image.png](https://p1-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/d5adf8d51162447896fbcb1a0773d5b4~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=665&h=1060&s=166456&e=png&b=1e2024)

从 Trae 的执行过程中可以看到：

*   AI 首先尝试使用 `import-url` 工具，但失败了。这是因为我们的 HTML 页面运行在本地（`localhost`），`html.to.design` 的远程服务器无法访问到它。
*   随后，AI 智能地切换到 `import-html` 工具，这次成功执行了。

然而，查看生成的结果，效果并不理想。设计稿内容不完整，似乎只有页面的部分内容被转换了。这很可能是因为 AI 在调用工具时，由于输入内容长度限制，自动截断了完整的 HTML 代码，导致了转换不完整。


![image.png](https://p9-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/0aac906f867f4649919a3f6761d8f83e~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=2196&h=1438&s=1007317&e=png&b=fdfdfd)

### 第四步：可靠的方案 - 直接上传文件

对于大型或本地的 HTML 文件，当前更可靠的方式是使用 `HTML to Design` 插件原生的文件上传功能。

在插件中切换到 “File” 选项卡，将我们第一步生成的 `healthy-diet-app-prototype.html` 文件拖拽或选择上传。


![image.png](https://p6-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/f570ffee5d1a4af9b5cf5c84e52666af~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=2706&h=1660&s=290214&e=png&b=fdfdfd)

### 最终效果

这次的转换效果非常惊艳，几乎 1:1 完美还原了 HTML 页面的所有视觉细节、布局和层级结构，证明了其强大的转换能力。


![image.png](https://p1-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/76c70768abd04f02b1448a252345a8f9~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=1095&h=1292&s=845449&e=png&b=d9e0ea)

无论是整体布局还是图层细节，都保留得非常完整，可以直接用于后续的设计迭代。


![image.png](https://p3-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/9780a76c53a6497bad26396e86cb9696~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=1337&h=1268&s=555596&e=png&b=252525)

**结论**：`HTML to Design` 是一个非常强大的网页转设计工具。虽然其 MCP 功能为自动化工作流提供了可能，但在处理大型本地文件时，目前还存在一些限制。对于需要高保真转换的场景，直接使用其文件上传功能是当前最稳定、效果最好的选择。

***

## 社区方案的探索：Figma Context MCP

社区开发者们也在积极探索解决方案，**[Figma Context MCP](https://github.com/GLips/Figma-Context-MCP)** 就是其中的一个代表。这类工具的目标是读取 Figma 设计稿的上下文信息，并尝试生成可以直接使用的前端代码。

### 工作原理

`Figma Context MCP` 的核心思想是“精确制导”。你不再是让 AI “看着整个屏幕”去猜测，而是通过复制一个指向特定图层、组件或画框的链接，为 AI 提供精准的上下文。MCP 服务会解析这个链接，获取该选区所有详细的设计数据（包括层级、样式、布局、字体、颜色等），并将其以结构化的形式提供给 Trae，从而生成代码。

### 详细使用步骤

**第一步：获取 Figma 个人访问令牌 (Personal Access Token)**

为了让外部工具能够安全地读取你的 Figma 文件，你需要先生成一个个人访问令牌。

1.  在 Figma 主页，点击左上角的头像，在下拉菜单中选择 `Settings`。
    ![image.png](https://p6-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/c8403f8b2b78440bb18ec078cdf026f3~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=622&h=670&s=61716&e=png&b=252525)
2.  在设置弹窗中，切换到 `Security` 标签页，在 `Personal access tokens` 区域点击 `Generate new token`。
    ![image.png](https://p3-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/16965cbfe36b4bbeafce4dbab87e8abd~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=2096&h=1450&s=275887&e=png&b=232323)
3.  为你的令牌命名（例如 “Trae-MCP”），并确保在 `Scopes`（权限范围）中，为 `File content` 和 `Dev resources` 至少授予只读权限。然后点击 `Generate token`。
    ![image.png](https://p9-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/872482fa39d84f61aff14e3690f67021~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=956&h=1278&s=116595&e=png&b=2d2d2d)
4.  **重要提示**：请立即复制并妥善保管新生成的令牌，因为出于安全考虑，这个令牌值在关闭窗口后将无法再次查看。

**第二步：在 Trae 中配置 MCP 服务**

许多优秀的社区 MCP 已经上架了 Trae 的 MCP 市场，这让配置过程变得非常简单。

1.  在 Trae 的 MCP 管理界面，搜索 “Figma”。
2.  在搜索结果中找到 `Figma AI Bridge`（一个实现了该功能的常用 MCP），点击配置。
3.  在配置窗口中，将上一步复制的 Figma 个人访问令牌粘贴进去，然后点击确认即可。
    ![image.png](https://p9-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/ecce3a22d2c5443bb0c935c365906706~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=670&h=867&s=65690&e=png&b=151619)

**第三步：从设计稿生成代码**

1.  **复制特定选区链接**：回到 Figma 设计稿，右键点击你想要生成代码的画框或图层，选择 `Copy/Paste as` -> `Copy link to selection`。这个操作可以为 AI 提供一个精确的目标，避免处理不相关的信息。
    ![image.png](https://p6-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/2d4fab8d4aba4462a6ea598bf45db17e~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=1942&h=1604&s=693763&e=png&b=282828)
2.  **向 Trae 发起生成请求**：打开 Trae 聊天窗口，输入你的要求，并附上刚刚复制的链接。例如：
    > 请根据我提供的 Figma 设计稿，使用 HTML 完成页面开发，请你严格按照 Figma 设计稿的内容进行开发，不要自己随意加入内容 <https://www.figma.com/design/7BxydzyACfQcUboen8sVo9/Untitled?node-id=76-92&t=hyCzgSMoV5M4deBA-4>
    > *(注意: 请将链接替换为你自己复制的实际链接)*
    > ![image.png](https://p1-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/e89c648797f249fabbc488a4fa36486b~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=663&h=1176&s=203001&e=png&b=191c1f)
### 效果与结论

Trae 会调用配置好的 MCP 服务，解析设计稿链接并生成代码。从最终的生成结果来看，目前通过这类社区 MCP 实现的代码转换，还难以达到 1:1 还原，但整体的布局、颜色和结构都非常接近。


![image.png](https://p9-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/3332c6f3b97a4948a231daac337e6520~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=1134&h=1552&s=242035&e=png&b=181818)

这种方式非常适合为开发提供一个良好的“起点”。当你的选区越小、越聚焦于一个具体的组件时，生成代码的准确度也越高。

## 官方出品：Figma Dev Mode MCP

除了社区方案，Figma 官方也推出了自己的 **[Dev Mode MCP Server](https://help.figma.com/hc/en-us/articles/32132100833559-Guide-to-the-Dev-Mode-MCP-Server)**。它的定位更侧重于将 Figma 的开发者模式（Dev Mode）中的精确设计规范，以协议的方式提供给 AI。

**核心理念与功能：**

官方 MCP 的核心目标不是一键生成完整页面，而是将 Figma 作为设计规范的“单一事实来源”。它允许开发者在 Trae 中直接查询和获取与 Figma Dev Mode 完全一致的设计信息，例如：

*   获取精确的设计 Token（如颜色、间距等变量）。
*   为选定的组件生成对应的代码片段（支持 CSS、SwiftUI、XML 等）。
*   读取组件的详细属性和布局信息。

**重要说明：**

根据官方文档，此功能目前仍处于 **Beta 测试阶段**，且**仅对付费的 Professional、Organization 或 Enterprise 订阅计划用户开放**。因此，对于免费用户来说，暂时还无法体验到这一官方集成。它的主要价值在于为使用付费计划的团队提供一个高度精准、与设计系统强绑定的开发辅助工具。

## 结论

Figma 与 AI 的结合，特别是通过 MCP 协议，正在开启一个全新的设计到开发（Design-to-Code）的工作范式。无论是利用社区方案快速生成原型，还是采用官方工具实现精准的规范驱动开发，Trae 都为开发者提供了一座连接设计与代码的强大桥梁。
