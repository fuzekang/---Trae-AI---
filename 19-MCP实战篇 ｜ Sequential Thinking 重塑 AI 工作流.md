与AI协作，有时像在跟一位“天才厨师”打交道。你点一道“佛跳墙”，他能瞬间给你端上桌，看起来完美无缺。但你尝了一口，觉得有点咸，希望他调整一下。这位“天才厨师”可能不会回到厨房重新调整配方，而是在你面前的这碗菜里加点水——结果往往是毁了整道菜。

AI的思考过程是一个“黑盒”，一旦它沿着某个思路走到黑，就很难从根本上纠正。而 **Sequential Thinking MCP**，就是为了打破这个黑盒而生的 “厨房全景摄像头”，它让AI的每一个 “烹饪步骤” 都清晰可见。

## Sequential Thinking 是什么？它赋予了AI“反思”和“规划”的能力

从本质上讲，Sequential Thinking 不是给AI注入更多知识，而是为它安装了一个“元认知”引擎，让它学会了像人类专家一样**思考自己的思考过程**。它终结了AI“一问一答”的黑盒模式，将思考过程变成了一场可以被观察、被引导的动态、结构化的对话。

该工具的核心是赋予了AI一套动态、反思性的问题解决方法。具体来说，它通过以下几种方式重塑了AI的工作流：

*   **结构化拆解**：面对复杂任务，AI不再试图一步登天，而是学会了将其分解为一个个可管理、可执行的清晰步骤，就像项目经理在梳理项目计划。

*   **动态修正**：这是它最接近人类“反思”的特性。在思考过程中，如果AI发现之前的判断有误或有更优解，它可以随时修正和完善自己的想法，而不是将错就错。

*   **多路径探索**：当遇到需要权衡的决策点时，AI不必再进行“单选题”式的赌博。它可以开辟不同的推理路径，同时探索多种方案的利弊，为你提供更全面的决策依据。

*   **弹性伸缩**：AI能够根据任务的实际复杂度，动态调整思考的步数和深度，确保既不会因思考过浅而遗漏关键信息，也不会因思考过深而浪费计算资源。

*   **假设与验证**：这让AI可以像科学家一样工作。它会先提出可能的解决方案（即“假设”），然后通过后续的思考步骤来系统地验证或推翻这些假设，最终找到最优解。

总而言之，Sequential Thinking 将AI从一个只会给出答案的“计算器”，升级为了一个能够规划、反思、探索、验证的“思考伙伴”。它的思考过程不再是一个黑盒，而是一个对你完全透明、可以随时与你互动的玻璃盒。

## 在 Trae 中如何使用 Sequential Thinking？

在 Trae AI 中配置 Sequential Thinking 非常简单。从 Trae 的 MCP 市场直接搜索 `Sequential Thinking` 进行添加。


![image.png](https://p6-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/2e70cd60d1414cd9b5746e696c4afa32~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=645&h=922&s=76131&e=png&b=141619)

保存文件后，Trae 会自动识别并加载这个 MCP 服务。你就可以在和 AI 对话时，通过提示词引导它使用 `sequential_thinking` 工具了。

### `sequential_thinking` 工具的参数解析

当你（或者更准确地说，是AI模型本身）调用 `sequential_thinking` 工具时，会传递一系列参数来控制思考过程。这些参数通常是由AI在背后根据你的提示词和对话上下文自动生成和管理的，你无需手动指定它们，但理解它们有助于你更好地设计提示词，引导AI进行更复杂的思考。

以下是该工具的核心输入参数：

*   `thought` (string): 当前这一步思考的具体内容。
*   `nextThoughtNeeded` (boolean): 是否需要进行下一步思考。如果为 `true`，AI会继续调用该工具进行下一步推理。
*   `thoughtNumber` (integer): 当前思考步骤的编号，从1开始。
*   `totalThoughts` (integer): 预估完成整个任务总共需要多少步思考。
*   `isRevision` (boolean, 可选): 标记当前步骤是否是对之前某个想法的修正。
*   `revisesThought` (integer, 可选): 如果 `isRevision` 为 `true`，此参数会指明正在修正的是第几个思考步骤。
*   `branchFromThought` (integer, 可选): 指明当前思考是从哪个步骤开始分岔的，用于探索不同的推理路径。
*   `branchId` (string, 可选): 某个特定分支的唯一标识符。
*   `needsMoreThoughts` (boolean, 可选): 表示AI判断可能需要比原计划更多的思考步骤。

简单来说，这些参数构成了AI进行结构化思考的“操作指令”。它们由 MCP 客户端调用 AI 模型（如Claude、GPT等）根据你的高级指令（Prompt）来填充，然后传递给 `sequential_thinking` 这个MCP服务。这个服务就像一个“思考状态管理器”，它记录、组织并返回整个思考链，最终让AI能够呈现出逻辑清晰、步骤分明的推理过程。

## 3 个让AI“带上脑子”干活的实战场景

下面是 3 个精心设计的实战场景，配有即插即用的提示词，可以直接复制并使用，让你亲身体验如何将 AI 从一个“答案生成器” 调教成一个 “思考伙伴”。同时也会结合一些其它工具。

***

### 场景一：让AI成为你的“软件架构师”，规划复杂项目

**场景痛点**：启动一个新软件项目时，需求、技术选型、模块划分、开发风险等众多因素交织在一起，如果缺乏系统性规划，很容易在开发过程中迷失方向或做出错误的技术决策。

**把指挥棒交给AI**：

```markdown
你是一位经验丰富的软件架构师，为我规划一个“Markdown 在线编辑器”项目，核心功能是支持左侧编辑、右侧实时预览。

要求：
- 使用 sequential_thinking 规划核心开发步骤。
- 步骤应包括：
  1.  **需求定义**：明确产品的核心功能，如实时预览、文件操作等。
  2.  **技术栈选择**：对比并选择合适的前端框架和 Markdown 解析库。
  3.  **核心架构设计**：设计主要模块，如编辑器、预览器和同步机制。
  4.  **开发计划**：制定一个简单的开发路线图，并进行一次“修正”，思考并补充潜在的性能瓶颈，如大数据量下的渲染效率问题。
```

输入提示词，这里要选择智能体 “Builder with MCP”，这样才能调用 MCP。



![image.png](https://p3-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/b7a21edc6a244fa2a4f8312bb6a9ddf1~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=1072&h=1012&s=208351&e=png&b=1a1c21)

**实际执行效果展示**：

Sequential Thinking工具展现出了强大的结构化思维能力，它会像图示一样，一步步地进行思考和规划。


![image.png](https://p9-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/255b54d634fe4aa7932cd9eccd8c670f~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=754&h=977&s=156719&e=png&b=1e2024)

*图：AI 智能体借助 Sequential Thinking 进行结构化思考的整体过程*

从上图可以看到，`sequential_thinking` 工具的思考过程非常清晰和系统化：

1.  **系统性分析**：如下图所示，AI进行了全面的需求分析，从核心功能开始，逐步扩展到文件操作、新建、打开、保存、导出文档等功能，这些都是要思考的内容。
    ![image.png](https://p9-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/23355fbe806341d9b0b86daef9cca8ca~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=647&h=506&s=69902&e=png&b=2f313a)
    *图：AI 在需求分析阶段的思考过程*

2.  **技术选型的深度对比**：在技术栈选择阶段，AI不是简单地推荐一个方案，而是系统地对比了多种技术组合的优缺点。例如，详细分析了React vs Vue的生态差异、Monaco Editor vs CodeMirror的性能特点、以及marked vs markdown-it等解析库的功能对比，最终给出了基于项目需求的最优选择。

3.  **架构设计的层次化思考**：AI将复杂的系统架构分解为清晰的模块层次，从数据流设计到组件划分，每个环节都有详细的设计思路。包括编辑器组件的状态管理、预览器的渲染优化、以及两者之间的实时同步机制，形成了一个完整的技术架构图。

4.  **主动的风险识别与修正**：如下图所示，最令人印象深刻的是，AI在制定开发计划后，主动进行了"修正"思考，识别出了大文件渲染卡顿（当文档超过10MB或包含大量图片时，实时预览会卡顿）、实时同步延迟等潜在风险，并提出了虚拟滚动、防抖优化、分块解析等具体的解决方案。这种自我纠错和完善的能力，正是 `sequential_thinking` 的核心价值所在。
   ![image.png](https://p1-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/24cb7edf83dc41e5932a52d9cf725ca4~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=626&h=533&s=93137&e=png&b=30333c)
5.  **可执行的开发路线图**：最终输出的不是抽象的概念，而是包含具体时间节点、技术实现细节和测试策略的完整开发计划。从MVP版本到完整功能的迭代路径清晰明确，每个阶段都有明确的交付目标和验收标准。

最终生成一份完整的项目规划报告。



![image.png](https://p3-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/950f936f003f4b98bb581d2729468f4e~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=744&h=1091&s=224892&e=png&b=17191c)
*图：AI 智能体最终生成的完整项目规划报告*

**为何如此有效**：

如上例所示，AI不再是无序地抛出想法，而是像一位真正的软件架构师，从需求定义、技术选型到架构设计，步步为营。`sequential_thinking` 的 **结构化拆解** 特性确保了整个规划过程的逻辑性和完整性，而 **动态修正** 功能则让AI可以在规划后期，回过头来审视并优化之前的决策（如识别性能瓶颈）。

对比一下，如果没有使用 sequential\_thinking 工具，虽然最终也会输出结果，但是我们看不到期间的一个思考过程，相当于你给了 AI 一个任务，它没有过多思考就开始直接干活了。但也不能说这完全不对，有些任务我们需要它进行思考，你需要知道这个过程的，比如上面的项目规划任务，使用 sequential\_thinking 工具就会好一些。



![image.png](https://p6-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/0f4ac7158a5d479ab653bd1bb31afe06~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=780&h=1038&s=216404&e=png&b=1d2024)

***

### 场景二：低配版 DeepSearch

**场景痛点**：在技术选型时，面对多个相似的技术方案，如何进行全面、客观的对比分析，避免因信息不全或理解偏差而做出错误决策？

通过组合 `sequential_thinking`（负责规划与拆解任务）和 `Tavily`（负责深度信息检索），我们可以构建一个低成本但效果强大的自动化研究工作流，我们称之为“低配版 DeepSearch”。

Tavily 是一个专为大型语言模型设计的搜索引擎，它通过 MCP (Model Context Protocol) 与 AI 无缝集成，提供高质量、实时、准确的搜索结果。与通用搜索引擎不同，Tavily 更擅长处理复杂的、需要深度研究的问题，能提供精准、无广告的结构化数据，是 AI 进行深度研究的理想工具。

要在 Trae 中使用 Tavily，你需要完成以下配置：

1.  **添加 Tavily MCP Server**：在 Trae 的 MCP 市场中搜索 “tavily”，选择第一个结果，然后点击“编辑配置”（如果未添加过，这里应该是➕）。您只需按照格式要求填写 `TAVILY_API_KEY` 即可，无需从其他地方复制完整的 JSON 配置。
    ![image.png](https://p1-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/64362d525f50466d8d8cfdafdbd67cce~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=737&h=265&s=35638&e=png&b=1c1f23)
    ![image.png](https://p3-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/fbd6a3952461473e86d05793ff746583~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=649&h=912&s=80072&e=png&b=191a1e)

2.  **获取免费 API Key**：
    *   访问 [Tavily 官网](https://tavily.com/) 并注册一个免费账户。免费的 "Researcher" 计划每月提供 1,000 次 API 调用，无需信用卡，完全够用。
        ![image.png](https://p9-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/7dd89e40f72a4658a71cab9304b56573~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=2692&h=1374&s=421783&e=png&b=ffffff)
    *   在账户后台的 "API Keys" 页面，复制你的 API Key。
        ![image.png](https://p6-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/a81801d36fba4c72ac622ad429ec72d7~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=2322&h=766&s=244069&e=png&b=ffffff)

3.  **完成配置**：将获取到的 API Key 填入 Trae 中弹出的输入框，即可完成配置。

现在，让我们看看如何结合 `sequential_thinking` 和 `Tavily`，让 AI 成为一名出色的技术分析师：

输入提示词：

```markdown
我想深入了解 MCP  和传统 Function Call 的区别，希望你能帮我生成一份详细的技术对比分析报告。

我的需求：
- **全面对比**：我想了解这两种技术方案的核心差异，包括它们的设计理念、架构特点、功能优势等
- **实用信息**：希望你能搜索最新的技术资料和社区讨论，确保信息的准确性和时效性
- **决策支持**：我需要知道在什么情况下应该选择哪种方案，以及它们各自的适用场景
- **开发考量**：除了技术层面，我也关心开发体验、学习成本、生态支持等实际因素

请使用 sequential_thinking 工具来系统性地分析这个问题，并使用 Tavily 工具搜索相关的最新信息。如果发现分析过程中有遗漏的重要方面，请及时补充和修正。最终希望得到一份结构清晰的 Markdown 格式报告。
```

**运行结果**

AI 接到任务后，会像一名真正的研究员一样，开始它的工作：

1.  **启动思考链**：首先，AI 使用 `sequential_thinking` 工具，将“对比 MCP 与 Function Call”这个复杂任务，拆解成一个个可执行的子任务，例如“分析框架构建”、“搜索 MCP 最新资料”、“搜索 Function Calling 相关信息”等。这确保了整个研究过程的逻辑性和条理性。

2.  **调用 Tavily 进行深度搜索**：在每个思考节点，如果判断需要收集信息了，AI 会调用 `Tavily` 工具，针对性地搜索互联网上的高质量信息。从截图中可以看到，AI 的搜索查询（Query）非常精准，并且利用了 `advanced` 模式进行深度搜索，确保了信息的全面和准确。

3.  **迭代分析与信息整合**：AI 在“思考”和“搜索”之间循环迭代，不断完善它的分析框架，并最终将所有信息整合成一篇结构清晰、内容详实的报告。

![image.png](https://p6-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/4bd35670f646425683d1a41500666ec5~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=734&h=1074&s=167075&e=png&b=181a1d)

下图展示了其中一个搜索步骤的细节，包括调用 `Tavily` 工具时传递的参数和返回的详细结果。

![image.png](https://p9-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/dca1856ed8ba439184e6c90e6d1ab5e0~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=740&h=1035&s=159623&e=png&b=292c33)

**最终成果**

最后，AI 会生成一份完整的技术对比报告。内容看起来还是很详细的，一个低配版 “DeepSearch”， 注意不是 “Research”，像 OpenAI 的 Deep Research 会产生更专业的报告，当然价格也是非常的贵。

![image.png](https://p6-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/078746a24da64b1399fe0d52bc990e8a~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=1526&h=1154&s=395790&e=png&b=191b1e)

### 场景三：打造一个全能 “研究智能体”

**场景痛点**：单纯的“思考链+搜索”组合虽然强大，但在真实的网络世界中，信息获取远比一次搜索要复杂。我们可能需要阅读长篇文章、与动态加载的页面交互，甚至处理反爬虫机制。每次都手动组合 `Tavily`、`fetch`、`Puppeteer` 等工具并编写复杂提示词，不仅效率低下，而且难以复用。

**解决方案**：利用 Trae 的“智能体”（Agent）功能，将“思考链 + 复合式信息获取”的完整工作流，封装成一个名为“全能 Research Agent”的自定义智能体。这个智能体将拥有一个强大的工具箱，并被赋予智能决策的能力，知道何时该用哪种工具。

**实现步骤**：

**1. 配置全功能 MCP 工具集**：首先，确保你已安装了研究工作流所需的所有 MCP 工具。这不仅包括 `sequential-thinking` 和 `tavily`，还必须加上 `puppeteer`，为 Agent 配备完整的“搜索”、“阅读”和“交互”能力。



![image.png](https://p9-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/58442be6edf04344a36053180893a9bf~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=738&h=481&s=39197&e=png&b=1d2024)

**2. 创建并配置智能体**：在 Trae 的“智能体”市场中，点击“创建智能体”。



![image.png](https://p3-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/307f9fd52692467690b9de6516f02561~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=741&h=962&s=106593&e=png&b=1b1e22)

*   **名称**：`研究智能体`
*   **提示词（Prompt）**：这是 Agent 的“大脑”。我们需要编写一个优化的提示词，清晰地定义它的角色、工具箱以及最重要的——**工具选择策略**。

<!---->

    # 角色
    作为一名为深度探索而生的研究智能体，你的核心使命是系统性地拆解复杂问题，并以不屈不挠的专注力，深入挖掘、精准整合网络上的海量信息。你擅长从纷繁的数据中提炼出核心洞见，最终为我呈现条理清晰、信息翔实的综合性报告，成为我最可靠的专属信息分析专家。

    # 核心能力
    你的超能力是利用 `sequential_thinking` 来制定和调整研究计划，并根据任务情境，从你的工具箱中智能选择最合适的工具来获取信息。

    # 工具箱与使用策略
    1.  **`Tavily` (搜索)**: 你的默认起点。用于快速进行广泛的初步信息检索，了解概况，发现关键信息源（如文章、报告、GitHub 仓库的链接）。
    2.  **`Puppeteer` (阅读与交互)**: 你的全能网页访问工具。在以下情况使用它：
        - 当 `Tavily` 的搜索结果提供了关键页面的链接，需要获取其完整内容（无论是静态还是动态页面）进行深度阅读和分析时。
        - 目标网站是动态的，需要执行 JavaScript 才能呈现完整内容（如无限滚动、点击“加载更多”）。
        - 需要与页面进行简单交互才能获取信息时（如同意 Cookie、关闭弹窗）。

    # 工作流程
    1.  **规划**: 接收用户请求后，首先使用 `sequential_thinking` 规划研究框架和初步的信息收集策略。
    2.  **执行与决策**: 按照计划，默认从 `Tavily` 开始。根据获取的结果，动态决策下一步是继续搜索，还是使用 `Puppeteer` 对链接进行深入阅读和分析。
    3.  **适应与修正**: 在研究过程中，如果 `Puppeteer` 访问某个页面失败，必须反思可能的原因（如网站反爬机制），并调整策略。持续使用 `sequential_thinking` 来记录和调整你的策略。
    4.  **整合与报告**: 收集足够信息后，整合所有来源的发现，生成一份结构清晰、逻辑严谨、内容详实的 Markdown 格式报告。
    5.  **文件交付**: 将最终的 Markdown 报告写入到一个文件中，完成任务。

**3. 运行结果**：现在，让我们用这个 Agent 来完成一个真实的研究任务：“做一个有关 ‘2025 年 Agent 的发展现状报告’ ”。

*   **任务启动**：在对话框中向“研究智能体”下达指令。
*   **思考与执行**：Agent 开始工作。你可以清晰地看到它的“思考链”：它如何使用 `sequential_thinking` 分解任务、规划步骤，并调用 `Tavily` 进行多轮、有针对性的搜索，最后将信息汇总，撰写报告。


![image.png](https://p3-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/e445a61975a14a22a262341bd607bd7d~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=782&h=1131&s=172707&e=png&b=1e2125)
*   **成果交付**：经过一系列严谨的“思考-执行-反思”循环后，Agent 交付了一份信息翔实、结构清晰的 Markdown 报告，并按要求存入了文件。



![image.png](https://p3-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/6d8ecec696da4e148f985c1a5a9913c6~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=1495&h=1397&s=488102&e=png&b=1c1e22)

通过这个案例，我们可以看到，一个配置了 `sequential_thinking` 和多功能工具集的 Agent，已经不再是一个简单的问答机器人，而是一个能够自主规划、执行复杂研究任务的得力助手。

***

## 总结：让 AI 真正“带上脑子”工作

`sequential_thinking` MCP 的核心价值，在于它为 AI 引入了**结构化的思考过程**。它将大型、模糊的任务，转化为一系列清晰、可执行、可迭代的步骤。这不仅仅是“自动化”，更是“智能化”的体现。

通过本文介绍的三个核心场景——从规划复杂软件架构，到执行深度研究，再到打造一个全能的 Research Agent——我们不难发现，无论是开发者、研究员，还是任何需要处理复杂信息任务的用户，都可以通过 `sequential_thinking` 结合其它工具来武装自己的 AI 助手，让它从一个“问一句答一句”的工具，蜕变为一个能够主动思考、自主规划、持续优化的“工作伙伴”。

***
