你是否曾好奇，一个 MCP Client (模型上下文协议客户端) 是如何与远端的 MCP Server (模型上下文协议服务器) 进行顺畅通信的？客户端如何发现服务器提供了哪些强大的工具？在面对众多工具时，它又是凭借什么机制来挑选出最合适的那个来处理我们的请求呢？

本文将带你揭开这些问题的面纱。我们将重点介绍如何借助 Trae 这样的人工智能助手，快速构建一个 MCP Client。这个客户端不仅能与我们上一章节中介绍的 MCP Server 进行交互，理论上也能连接任何遵循 MCP 协议的服务器。通过本文的实践，你将体验到 AI 在辅助编程方面的强大能力，并深入理解 MCP Client 的工作原理。

## 一、准备工作：获取阿里千问 API Key

在开始编码之前，我们需要一个大语言模型 (LLM) 的 API Key。这是因为 MCP Client 通常依赖 LLM 来理解用户意图并决定是否及如何使用 MCP Server 提供的工具。本文中，我们的 MCP Client 将使用阿里云的千问模型。

请按照以下步骤获取你的 API Key：

1.  访问[阿里云百炼大模型服务平台](https://bailian.console.aliyun.com/?spm=a2c4g.11186623.0.0.2fc948233ZRN85\&tab=api#/api/?type=model\&url=https%3A%2F%2Fhelp.aliyun.com%2Fdocument_detail%2F2712576.html)。
2.  登录你的阿里云账户。如果还没有账户，需要先注册一个。
3.  在平台中，找到 [API Key 管理](https://bailian.console.aliyun.com/?spm=a2c4g.11186623.0.0.52457980Egsp8v\&tab=model#/api-key)的相关部分。通常，你需要开通百炼的模型服务 (首次使用会提供免费额度)。
4.  创建或查看你的 API Key。请务必妥善保管好这个 Key，不要泄露给他人，以防不必要的安全风险或费用产生。


![image.png](https://p9-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/3f03a87842a247f09ffb2c9be59011a3~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=2426&h=1228&s=139494&e=png&b=93939c)
## 二、借助 Trae 快速构建 MCP Client

不需要从零开始写代码，借助 Trae 开发这个 MCP Client。通过向 Trae 提供清晰的需求和参考文档，它能够快速生成初始的代码框架，并根据后续的测试和反馈进行迭代修改。

我向 Trae 提出的初始需求大致如下（这个提示词是我优化过了好几次的结果，你可以直接使用）：

```markdown
构建一个 MCP Client，需求如下：

1. 使用 TypeScript 语言
2. 代码要简洁，易读，易维护。要适当添加注释。
3. 给一个 READEME.md 文件，说明如何使用这个 MCP Client。
4. MCP Client 实现要完全遵循 MCP 协议。
5. 请根据我提供的已经验证过 MCP 服务器进行自测，你需要建立一个 MCP Server 的配置文件，具体配置信息后续我会填充，当前你可按照下面给的示例填充
6. 使用 OpenAI SDK 替换 @anthropic-ai/sdk，可以兼容更多的大模型，你需要将模型的配置信息放到 .env 文件中，你可以创建一个 .env 的 example 文件

请一定认真阅读以上需求，并严格遵守。实现过程中请一定参考以下文档：
1. 针对客户端开发者 MCP 开发指南 https://modelcontextprotocol.io/quickstart/client#node
2. MCP 核心架构 https://modelcontextprotocol.io/docs/concepts/architecture
3. TypeScript 开发的 MCP Client 示例 https://github.com/modelcontextprotocol/quickstart-resources/blob/main/mcp-client-typescript/index.ts
4. llms-full.txt https://modelcontextprotocol.io/llms-full.txt
5. 用于调试的 MCP 服务器配置示例
  {
    "mcpServers": {
      "weather-mcp-server": {
      "command": "node",
      "args": ["/Users/ai/Desktop/ai/trae/trae-weather-mcp-server/dist/index.js"],
      "env": {
        "AMAP_API_KEY": "xxxx"
      }
    }
  }
  
6. 使用 OpenAI SDK 替换 @anthropic-ai/sdk，使用阿里 Qwen API https://bailian.console.aliyun.com/?spm=a2c4g.11186623.0.0.2fc948233ZRN85&tab=api#/api/?type=model&url=https%3A%2F%2Fhelp.aliyun.com%2Fdocument_detail%2F2712576.html
```

Trae 根据这些指令，生成了项目的初步结构和核心代码。还介绍了使用方法，如下图所示：

![image.png](https://p3-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/0db8224926474c9a8bffc14405115b33~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=811&h=940&s=193715&e=png&b=2a2e35)

![image.png](https://p3-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/6983d032d624426c8c7a3d8cfa7a9bb6~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=828&h=1113&s=210251&e=png&b=1b1d21)

![image.png](https://p1-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/c2ab4f8dd2ef44ce9041e0d0f63d9f2d~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=833&h=844&s=122019&e=png&b=1e2125)

## 三、配置与初次运行

在 Trae 生成了第一版代码后，我们需要进行一些配置。

### 环境变量配置

首先，创建一个 `.env` 文件，用于存放敏感信息和模型配置。

复制 `.env.example` 文件内容到 `.env` 文件中，.env 文件不要提交到 git 仓库。

```env
# 阿里云千问 API Key (或其他兼容 OpenAI API 格式的 LLM API Key)
OPENAI_API_KEY="YOUR_API_KEY_HERE"

# LLM API 的 baseURL (例如阿里云的千问 API 地址)
OPENAI_BASE_URL="https://dashscope.aliyuncs.com/compatible-mode/v1"

# 使用的 LLM 模型名称
OPENAI_MODEL="qwen-plus" 

# LLM 生成回复时的最大 token 数量（可选）
MAX_TOKENS="1500"

# LLM 生成回复时的温度参数，控制创造性，0.0 - 2.0
TEMPERATURE="0.7"
```

将你的实际 API Key 和其他信息填入 `.env` 文件。

### MCP Server 配置

接下来，我们需要一个 MCP Server 的配置文件，告诉客户端可以连接哪些服务器。创建一个 `mcp-servers.json` 文件：

```json
{
  "mcpServers": {
    "weather-mcp-server": {
      "command": "node",
      "args": ["/path/to/your/trae-weather-mcp-server/dist/index.js"],
      "env": {
        "AMAP_API_KEY": "YOUR_AMAP_API_KEY"
      }
    }
    // 你可以在这里添加更多其他 MCP Server 的配置
  }
}
```

**注意**:

*   请将 `args` 中的路径修改为你实际的 `trae-weather-mcp-server` (上一章节中开发的服务器) 的 `index.js` 文件路径。
*   如果你的天气服务器需要高德地图 API Key，请在 `env` 中配置 `AMAP_API_KEY`。

### 首次运行

配置完成后，我们可以尝试运行 MCP Client。通常，可以通过类似 `npm start` 或 `node build/index.js` (取决于你的 `package.json` 配置) 的命令来启动。

如果一切顺利，客户端会连接到 `mcp-servers.json` 中配置的默认服务器 (或你通过命令行参数指定的服务器)。连接成功后，客户端会列出该服务器提供的所有工具。

如下图所示，我们的客户端成功连接并加载了 `weather-mcp-server` 提供的两个工具：`get_city_adcodes` 和 `get_weather_forecast`。


![image.png](https://p9-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/b48f7e83d44c4e6294831b0494991279~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=822&h=452&s=60422&e=png&b=181a1d)

## 四、交互与迭代

### 初次查询

让我们尝试输入 "苏州天气"。


![image.png](https://p1-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/b30054e9a72c4ffaa0cdcfb9659fecbc~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=1003&h=402&s=75948&e=png&b=181a1d)

如图所示，MCP Client 接收到查询后，通过 LLM 判断应该使用 `get_city_adcodes` 工具。它成功调用了这个工具，并获得了苏州的城市编码 "320500"。这符合我们的预期。

### 上下文关联问题

接下来，我们尝试继续刚才的对话，输入 "继续查询天气"。


![image.png](https://p3-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/5134f57ae2164b75837efa22f1a3d7b4~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=643&h=241&s=24275&e=png&b=181a1d)

我们发现，这次客户端似乎没有理解我们的意图。它提示我们需要提供具体的城市名称或编码，说明它没能关联上一次查询中获取到的 "苏州" 这个上下文信息。

### 使用 Trae 修复上下文问题

为了解决这个问题，我再次求助于 Trae。我向 Trae 描述了问题，并给出了这样的提示：

> "用户查询交互的地方，如果第二次输入内容无法关联上一次的上下文，请先做一个上下文记录"


![image.png](https://p9-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/37d1a5a1747a4395b57fbc8aa0f22a29~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=822&h=266&s=47406&e=png&b=202227)

![image.png](https://p1-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/70ecdd306cd64a51a39498f942b9d9da~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=830&h=816&s=173388&e=png&b=191b1e)

Trae 理解了这个需求，并帮助修改了代码，主要是确保客户端能够保存和传递完整的对话历史给 LLM。这样，LLM 在后续的交互中就能参考之前的对话内容。

### 修复后验证

代码修复并重新运行客户端后，我们再次进行测试：

1.  输入 "苏州天气"。客户端依然正确调用 `get_city_adcodes` 工具，返回苏州的城市编码。
2.  接着输入 "继续查询天气"。


![image.png](https://p1-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/21fdd1a117fe4653a04a7d7b12bd79fc~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=674&h=415&s=44507&e=png&b=181a1d)

这次，如图所示，客户端成功理解了我们的意图！它利用了上一轮对话中获取的城市编码 (隐式地，通过对话历史传递给了 LLM)，并正确调用了 `get_weather_forecast` 工具，查询并返回了苏州的天气预报。这表明上下文关联的问题得到了解决。

## 五、关于单工具调用的说明

你可能已经注意到，在当前的 MCP Client 实现中，每次用户输入后，如果 LLM 决定使用工具，它通常只会选择并调用一个工具。当这个工具执行完毕并返回结果后，LLM 会基于这个结果生成一个回复。如果还需要进一步的操作或调用其他工具，往往需要用户再次输入指令。

例如，在查询天气时：

1.  第一次输入 "苏州天气"，触发 `get_city_adcodes` 工具。
2.  LLM 拿到城市编码后，可能会直接回复城市编码，或者简单说明已找到。
3.  用户需要再次输入 "继续查询天气" 或 "用这个编码查天气"，才能触发 `get_weather_forecast` 工具。

这是因为我们构建的是一个相对简单的 MCP Client。它的核心逻辑是：接收用户输入 -> LLM 判断 -> (可选) 调用一个工具 -> LLM 根据工具结果生成回复。

在更复杂的场景中，一个任务可能需要多个工具协作完成，或者一个工具的输出是另一个工具的输入。高级的 MCP Client 或 Agentic (智能体) 应用可能会实现更复杂的工具调用逻辑，例如：

*   **自动工具序列调用**：LLM 在一次思考中规划出需要按顺序调用的多个工具。
*   **并行工具调用**：如果 LLM 和服务器支持，可以同时调用多个不相关的工具。
*   **更长的思考链**：LLM 进行多轮次内部思考和工具调用，直到任务完成，最后给用户一个综合性的答复。

我们当前的客户端主要演示了 MCP 的基本交互流程和 Trae 辅助开发的能力。实现更高级的工具使用策略是后续可以探索的方向。

## 六、核心代码解读

本次实现的 MCP Client 的核心代码如下。下面我们对其关键部分进行解读，这与 [MCP 官方文档中客户端开发指南](https://modelcontextprotocol.io/quickstart/client#node) 的思路有共通之处。

### 1. 初始化与配置加载

```typescript
// 引入必要的模块
import OpenAI from "openai";
import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { StdioClientTransport } from "@modelcontextprotocol/sdk/client/stdio.js";
import readline from "readline/promises";
import dotenv from "dotenv";
// ... 其他模块

// 加载环境变量 (API Key, Model, Base URL 等)
dotenv.config();

class MCPClient {
  private mcp: Client; // MCP SDK 客户端实例
  private openai: OpenAI; // OpenAI SDK 实例 (用于与 LLM 通信)
  private transport: StdioClientTransport | null = null; // MCP 传输层
  private tools: OpenAITool[] = []; // 格式化后的工具列表，供 LLM 使用
  private conversationHistory: OpenAI.Chat.Completions.ChatCompletionMessageParam[] = []; // 对话历史

  constructor() {
    // 初始化 OpenAI 客户端，配置 API Key, Base URL 等
    this.openai = new OpenAI({
      apiKey: process.env.OPENAI_API_KEY,
      baseURL: process.env.OPENAI_BASE_URL,
    });

    // 初始化 MCP 客户端，可指定名称和版本
    this.mcp = new Client({ 
      name: "my-mcp-client", 
      version: "1.0.0" 
    });
  }

  // 加载 mcp-servers.json 配置文件
  private async loadServerConfig(): Promise<MCPServersConfig> { /* ... */ }
}
```

这部分代码负责引入依赖，加载环境变量，并定义 `MCPClient` 类。构造函数中初始化了与 LLM 通信的 `OpenAI` 实例和与 MCP Server 通信的 `Client` 实例。`conversationHistory` 数组是实现上下文记忆的关键。

### 2. 连接服务器与加载工具

```typescript
async connectToServer(serverName: string): Promise<void> {
  const config = await this.loadServerConfig();
  const serverConfig = config.mcpServers[serverName];
  // ... 错误处理

  // 创建 StdioClientTransport，用于通过标准输入输出与子进程 MCP Server 通信
  this.transport = new StdioClientTransport({
    command: serverConfig.command,
    args: serverConfig.args,
    env: { ...process.env, ...serverConfig.env }, // 合并环境变量
  });

  // 使用 transport 连接 MCP Server
  await this.mcp.connect(this.transport);
  console.log(`✅ Connected to MCP server: ${serverName}`);

  // 连接成功后，加载服务器提供的工具
  await this.loadTools();
}

private async loadTools(): Promise<void> {
  const toolsResult = await this.mcp.listTools(); //向 MCP Server 请求工具列表
  
  // 将 MCP Server 返回的工具描述转换为 OpenAI LLM 理解的格式
  this.tools = toolsResult.tools.map((tool) => ({
    type: "function" as const,
    function: {
      name: tool.name,
      description: tool.description || "",
      parameters: tool.inputSchema, // 工具的输入参数 JSON Schema
    },
  }));
  // ... 打印加载的工具信息
}
```

`connectToServer` 方法根据配置启动并连接到指定的 MCP Server。核心是 `StdioClientTransport`，它使得客户端可以与作为子进程运行的服务器通过标准输入/输出进行通信。

`loadTools` 方法调用 MCP Server 的 `listTools` 标准接口，获取工具信息，并将其转换为 LLM (如 OpenAI Chat Completions API) 所需的格式。

### 3. 处理用户查询与工具调用

```typescript
async processQuery(query: string): Promise<string> {
  // 1. 将用户本轮查询添加到对话历史
  this.conversationHistory.push({
    role: "user",
    content: query,
  });

  // 2. 调用 LLM，传入完整的对话历史和可用工具列表
  const response = await this.openai.chat.completions.create({
    model: OPENAI_MODEL, // 例如 "qwen-plus"
    messages: [...this.conversationHistory], // 包含上下文的完整对话历史
    tools: this.tools.length > 0 ? this.tools : undefined, // 提供的工具
    // ... 其他参数如 max_tokens, temperature
  });

  const choice = response.choices[0];
  const message = choice?.message;

  if (!message) throw new Error("No response from OpenAI");

  let assistantResponseContent = "";

  // 3. 判断 LLM 是否要求调用工具
  if (message.tool_calls) {
    // 将 LLM 的工具调用决策也加入历史 (作为 assistant 的一部分)
    this.conversationHistory.push({ 
        role: "assistant", 
        content: message.content, // LLM 在调用工具前可能说的话
        tool_calls: message.tool_calls 
    });

    for (const toolCall of message.tool_calls) {
      const toolName = toolCall.function.name;
      const toolArgs = JSON.parse(toolCall.function.arguments || "{}");

      // 3a. 实际调用 MCP Server 提供的工具
      const toolResult = await this.mcp.callTool({
        name: toolName,
        arguments: toolArgs,
      });

      // 3b. 将工具执行结果加入对话历史
      this.conversationHistory.push({
        role: "tool",
        tool_call_id: toolCall.id,
        name: toolName, // 可选，OpenAI schema 里通常只有 tool_call_id 和 content
        content: JSON.stringify(toolResult.content), // 工具返回的内容
      });

      // 3c. 再次调用 LLM，让它基于工具的返回结果生成最终回复
      const finalResponse = await this.openai.chat.completions.create({
        model: OPENAI_MODEL,
        messages: [...this.conversationHistory], // 此时历史中已包含工具调用的结果
        // ...
      });
      assistantResponseContent = finalResponse.choices[0]?.message?.content || "";
    }
  } else {
    // 如果 LLM 没有调用工具，直接使用它的回复
    assistantResponseContent = message.content || "";
  }

  // 4. 将 LLM 最终的文本回复加入对话历史
  if (assistantResponseContent) {
    this.conversationHistory.push({
      role: "assistant",
      content: assistantResponseContent,
    });
  }
  
  // 限制对话历史长度，防止 token 超限
  this.limitConversationHistory();

  return assistantResponseContent;
}
```

`processQuery` 是客户端的核心逻辑：

1.  **维护对话历史**：用户的输入、AI 的回复、工具的调用和结果都被记录在 `conversationHistory` 中。这是实现多轮对话上下文的关键，也是 Trae 协助修复问题的核心点。
2.  **LLM 初次调用**：将当前用户查询连同历史记录、可用工具列表一起发送给 LLM。
3.  **处理工具调用**：
    *   如果 LLM 决定调用工具 (返回 `tool_calls`)，客户端会解析出工具名称和参数。
    *   通过 `this.mcp.callTool()` 调用 MCP Server 上的实际工具。
    *   将工具的执行结果再次加入对话历史。
    *   **关键步骤**：再次调用 LLM，但这次的输入包含了工具的执行结果。这使得 LLM 能够理解工具输出了什么，并基于此生成更自然的、总结性的回复。
4.  **最终回复**：LLM 生成的最终文本回复被返回给用户，并存入对话历史。
5.  **历史管理**：`limitConversationHistory` (代码中未完全展示，但逻辑上会存在) 用于控制对话历史的长度，避免因上下文过长超出 LLM 的处理限制。

### 4. 交互循环与清理

```typescript
async chatLoop(): Promise<void> {
  const rl = readline.createInterface({ /* ... */ }); // 用于命令行交互
  console.log("🚀 MCP Client Started!");
  // ... 打印帮助信息

  while (true) {
    const userInput = await rl.question("🔍 Query: ");
    if (userInput.toLowerCase() === "quit") break;
    if (userInput.toLowerCase() === "clear") {
        this.clearConversationHistory(); // 清除对话历史
        continue;
    }
    // ... 其他特殊命令如 'stats', 'help'

    const response = await this.processQuery(userInput);
    console.log("📝 Response:", response);
  }
  rl.close();
  await this.cleanup();
}

async cleanup(): Promise<void> {
  if (this.transport) {
    await this.transport.close(); // 关闭与 MCP Server 的连接
  }
}
```

`chatLoop` 提供了命令行的用户交互界面，接收用户输入，调用 `processQuery` 处理，并显示结果。它还支持一些如 `quit`, `clear` (清除历史) 等特殊命令。

`cleanup` 方法确保在客户端退出时，能正确关闭与 MCP Server 的连接。

### 5. 主程序入口

```typescript
async function main() {
  const client = new MCPClient();
  // ... 选择或指定要连接的服务器名称
  await client.connectToServer(serverName);
  await client.chatLoop();
}

main().catch(console.error);
```

`main` 函数是程序的入口点，它创建客户端实例，连接到服务器，然后启动聊天循环。

这段核心代码展示了一个功能完备的 MCP Client 如何通过 LLM 与 MCP Server 协同工作，实现了工具的动态发现、基于上下文的智能调用，以及多轮对话管理。

## 七、MCP Client 工作流程图

为了更直观地理解 MCP Client 的工作流程，下面是一个简化的流程图：


![image.png](https://p9-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/680feed27af149acb3079289cb7726ab~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=641&h=1274&s=74328&e=png&b=ffffff)

**流程说明**：

1.  用户输入查询。
2.  查询被添加到对话历史中，以保持上下文。
3.  LLM (例如千问) 接收到包含完整对话历史和可用工具列表的请求。
4.  LLM 分析请求：
    *   如果认为需要调用工具，它会指定工具名称和参数。
    *   如果不需要工具，或它可以直接回答，则跳过工具调用。
5.  如果需要调用工具：
    *   MCP Client 通过 MCP SDK 调用相应的 MCP Server 工具。
    *   工具的执行结果被加回到对话历史中。
    *   LLM 再次被调用，这次它会参考工具的执行结果来生成一个更完善、更自然的回复。
6.  如果不需要工具，LLM 直接生成回复。
7.  最终的答复被添加到对话历史，并显示给用户。
8.  系统等待用户下一次输入。

这个循环清晰地展示了对话历史在维持上下文、以及 LLM 在工具选择和结果解读中的核心作用。

## 八、总结

通过本文的实践，我们成功地借助 Trae 这一 AI 编程助手，快速构建并迭代了一个基于 TypeScript 的 MCP Client。我们经历了从配置环境、初次运行、发现问题、再到利用 Trae 修复问题的完整过程。特别是在处理对话上下文关联的问题上，Trae 提供的帮助显著提高了开发效率。

我们还深入探讨了 MCP Client 的核心工作机制：它如何通过 LLM 理解用户意图，如何发现和调用 MCP Server 提供的工具，以及对话历史在多轮交互中的重要性。虽然我们实现的客户端在工具调用策略上相对简单 (一次交互主要调用一个工具)，但它为我们理解更复杂的 AI Agent 应用打下了坚实的基础。
