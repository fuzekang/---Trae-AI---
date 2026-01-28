最近 AI 领域有个热门的新秀叫做 MCP（模型上下文协议）。它像一个万能插座，可以让各种 AI 模型轻松连接外部工具和服务。本文会先简单回顾一下大家熟悉的 Function Call 技术，然后详细介绍 MCP 是什么，它和 Function Call 有什么不同，以及它的核心架构和实际应用场景。

## 模型的局限性

我们用 ChatGPT 这类应用和大模型对话时，通常是输入一段文字，模型返回一段文字。但是模型的知识是有时间限制的，如果我们想让模型返回当前时间或查询当前天气，是做不到的。如果模型能调用外部工具，比如查询天气的 API 或获取当前时间的函数，就能获得更多信息。

于是，Function Call 就诞生了。

## 最开始的方案 Function Call

Function Call（函数调用）是 OpenAI 推出的一种功能，在 2023 年 6 月提出，它允许开发者将外部函数定义传递给模型，使模型能够结构化数据，从而调用一些外部工具。简单来说，Function Call 使 AI 模型可以 "意识到" 它需要调用特定函数来完成用户的请求。

这个思路是很好的，至今也还有一些应用在用 Function Call 来实现一些功能。例如 MCP Client 的实现中，就使用了 Function Call 让 AI 大模型来发现 MCP 服务器，后续在讲到实现一个 MCP Client 时你的理解应该会更深刻。

### Function Call 的工作原理

Function Call 的工作流程主要包括以下几个步骤：

1.  **定义函数**：开发者需要先定义函数的名称、描述和参数格式
2.  **传递函数定义**：将函数定义作为参数传给模型
3.  **模型决定调用**：模型根据用户的输入决定是否需要调用函数
4.  **处理函数输出**：开发者获取模型返回的函数调用请求，实际执行函数，再将结果传回模型
5.  **模型生成最终回复**：模型使用函数的返回结果，生成对用户的自然语言回答

下面是一个 Function Call 的流程图：

![image.png](https://p9-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/40d4c613735741ccb86c33c54ae12c5c~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=1694&h=822&s=110265&e=png&b=fefefe)
### Function Call 伪代码示例

以获取天气信息为例，流程如下：

```javascript
// 1. 定义函数结构
const tools = [
  {
    type: "function",
    function: {
      name: "get_weather",
      description: "获取指定地点的天气信息",
      parameters: {
        type: "object",
        properties: {
          location: {
            type: "string",
            description: "城市名称，如北京、上海"
          },
          unit: {
            type: "string",
            enum: ["celsius", "fahrenheit"],
            description: "温度单位"
          }
        },
        required: ["location"]
      }
    }
  }
];

// 2. 调用模型，传入函数定义
const response = await openai.chat.completions.create({
  model: "gpt-4o",
  messages: [{ role: "user", content: "北京今天的天气怎么样？" }],
  tools: tools
});

// 3. 模型返回函数调用请求
const toolCalls = response.choices[0].message.tool_calls;
// 例如: { name: "get_weather", arguments: '{"location":"北京","unit":"celsius"}' }

// 4. 实际执行函数
const weatherResult = await getWeatherData(JSON.parse(toolCalls[0].function.arguments));
// 返回结果如: { temperature: 25, unit: "celsius", description: "晴天" }

// 5. 将结果传回模型
const finalResponse = await openai.chat.completions.create({
  model: "gpt-4o",
  messages: [
    { role: "user", content: "北京今天的天气怎么样？" },
    response.choices[0].message,
    { role: "function", name: "get_weather", content: JSON.stringify(weatherResult) }
  ]
});

// 模型生成最终回答: "今天北京天气晴朗，气温25摄氏度。"
```

### Function Call 的局限性

虽然 Function Call 很强大，但它也存在一些局限性：

1.  **封闭生态系统**：每个 AI 提供商（如 OpenAI、Anthropic、Google）都有自己的函数调用实现方式，缺乏统一标准
2.  **复杂性管理**：随着函数数量增加，管理变得复杂
3.  **实现差异**：不同模型和提供商的函数调用能力可能有差异
4.  **缺乏模块化**：难以在不同 AI 应用程序之间共享和重用工具
5.  **有限的功能集**：自动决策和处理能力有限

## 为什么是 MCP？

这些局限性促使了更具通用性的解决方案的出现 — MCP（模型上下文协议）。

MCP 的全称是 "模型上下文协议"（Model Context Protocol, MCP）。它是一种标准协议，目的是让外部工具和服务能无缝地与 AI 大模型应用程序进行交互。由 Anthropic 公司于 2024 年 11 月推出，就是那个开发了网红大模型 Claude 的公司。目前以开源的形式发布，任何人都可以使用。

我们可以把 MCP 想成一个 USB-C 接口。就像 USB-C 可以连接各种设备一样，MCP 可以让 AI 模型连接各种数据源和工具。

下面是最近比较火的一个图，能很好的解释 MCP 的作用。

<div align="center">
  <img src="https://p3-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/1f9eb6f4e2684b1482d33898fe10c275~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=720&#x26;h=405&#x26;s=33186&#x26;e=webp&#x26;b=f8f2e9" alt="MCP vs Traditional APIs">
</div>

图参考：[`Traditional APIs vs. Model Context Protocol (MCP): A Comparison`](https://medium.com/@srini.hebbar/traditional-apis-vs-model-context-protocol-mcp-a-comparison-fd39af91a27f)

类比 Web 开发场景，前端负责展示界面，后端负责提供数据，中间通过 HTTP 协议和定义的接口进行通信，后端只要把接口定义好，不需要关注前端用什么语言和框架，大家各司其职只需负责自己的部分。

通过 MCP 协议，我们就可以让 AI 大模型专注于做它擅长的事情，对应的工具部分就交给 MCP 服务器来完成，两者实现了解耦，互不干扰。

与 Function Call 相比，MCP 提供了一个更加开放、标准化的方式来连接 AI 模型与外部工具：

1.  **开放标准**：不依赖于特定的 AI 提供商
2.  **统一接口**：不同工具和服务可以使用同一套协议
3.  **可插拔架构**：工具可以轻松添加和移除
4.  **跨平台兼容**：可以在不同的 AI 应用中使用相同的工具，只需编写一次 Server 代码，可在其它实现了 Client 协议的工具中使用
5.  **开源生态**：目前社区有大量开源的 MCP Server，可以直接拿来使用。

而此前最早推出 Function Call 的 OpenAI，也[宣布支持 MCP 了](https://x.com/OpenAIDevs/status/1904957755829481737)。这让 MCP 的生态更加繁荣。进一步奠定了 MCP 作为 AI 领域标准协议的地位。

<div align="center">
  
![image.png](https://p3-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/3dd8c4336a5e469da66be18389eebb07~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=751&h=586&s=101068&e=png&b=000000)
</div>

## MCP 的基本结构

MCP 用客户端和服务器的方式工作。一个应用程序可以连接多个服务器：

<div align="center">
  
![image.png](https://p6-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/af4b614ded2f44d6ad2be331af028117~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=971&h=556&s=71700&e=png&b=fefefe)
</div>

*   **MCP 主机**：比如 Trae IDE、Claude Desktop 等这些工具。
*   **MCP 客户端**：与服务器保持 1:1 连接的协议客户端。例如 Trae 内部就已经实现了 MCP 客户端，我们只需要配置 MCP 服务器就可以在 Trae 智能体中使用。
*   **MCP 服务器**：通过标准化的模型上下文协议提供特定功能的轻量级程序。
*   **本地数据源**：MCP 服务器可以安全访问的计算机文件、数据库和服务。
*   **远程服务**：MCP 服务器可以连接的互联网上的外部系统（如 API）

最后两个本地数据源和远程服务和 MCP 已经没什么关系了，MCP 服务器只是调用它们来提供服务。

## MCP 客户端

MCP 客户端是实现了模型上下文协议的应用程序，它们能够连接到 MCP 服务器并使用其提供的功能。目前市场上已有多种 MCP 客户端，支持不同程度的 MCP 特性。

不同的 MCP 客户端支持不同的功能组合，下面是一些主要客户端的功能支持对比：

| 客户端            | Resources | Prompts | Tools | Sampling | Roots | 备注         |
| -------------- | --------- | ------- | ----- | -------- | ----- | ---------- |
| Claude Desktop | ✅         | ✅       | ✅     | ❌        | ❌     | 支持本地和远程服务器 |
| Trae           | ❌         | ❌       | ✅     | ❌        | ❌     | 支持工具功能     |
| Cursor         | ❌         | ❌       | ✅     | ❌        | ❌     | 支持工具功能     |
| Cline          | ✅         | ❌       | ✅     | ❌        | ❌     | 支持工具和资源    |

**MCP 客户端的核心功能**

MCP 客户端主要支持以下核心功能：

1.  **Resources (资源)** - 允许服务器向客户端暴露数据和内容，由应用程序控制使用
2.  **Prompts (提示)** - 允许创建可重用的提示模板和工作流，由用户控制
3.  **Tools (工具)** - 使 AI 模型能够执行服务器提供的操作，由模型控制，这是目前支持、使用最广泛的
4.  **Sampling (采样)** - 允许服务器通过客户端请求 LLM 完成，目前部分客户端支持
5.  **Roots (根)** - 定义服务器可以操作的边界，目前少数客户端支持

上面介绍的 MCP 客户端基本上都是一些应用程序，如 Trae、Cursor。

除了应用程序以外，如果 AI 大模型实现了 MCP 客户端协议，也可以作为 MCP 客户端。例如，阿里的 Qwen3 已经原生实现了 MCP 协议。

## MCP 服务器

MCP 服务器是实现了模型上下文协议的轻量级程序，它们向 AI 模型提供特定的功能和数据访问能力。

MCP 服务器可以按照功能大致分为以下几类：

1.  **文件和系统操作**：文件系统访问、操作系统命令执行、内存管理
2.  **代码和开发工具**：版本控制系统集成（Git、SVN）、代码分析和生成、IDE 集成
3.  **数据存储和检索**：关系型数据库（MySQL、PostgreSQL）、NoSQL 数据库（MongoDB、Redis）、向量数据库
4.  **网络和 API**：网络搜索、HTTP 请求、API 集成（如 GitHub API、Twitter API）
5.  **专业领域工具**：图像处理、文档处理、金融数据分析

#### MCP 服务器的特点

1.  **专一性**：每个服务器通常专注于提供特定领域的功能
2.  **轻量级**：设计为运行在本地或远程的小型服务
3.  **标准化接口**：遵循 MCP 协议规范，确保与各种客户端兼容
4.  **隔离性**：各服务器之间相互独立，一个服务器的故障不会影响其他服务器

#### 寻找和使用 MCP 服务器

在开发自己的 MCP 服务器前，建议先了解现有的服务器资源，避免重复造轮子。以下是获取 MCP 服务器的主要渠道：

1.  **官方 MCP 服务器仓库**

MCP 官方维护的 MCP 服务器 GitHub 仓库 [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) 提供了大量参考实现，包括官方集成的第三方社区维护的 MCP 服务器。

<div align="center">
 
![image.png](https://p6-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/0f192c55ea9941d88497ed5bd859b25c~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=1291&h=1146&s=290483&e=png&b=ffffff)
</div>

2.  **MCP.so 平台**

[MCP.so](https://mcp.so/) 是一个由 Trae 赞助的第三方 MCP 服务器聚合平台，汇集了众多社区开发的 MCP 服务器。这个平台提供了分类浏览、搜索和安装指南，是寻找特定功能服务器的便捷途径。

<div align="center">
  
![image.png](https://p6-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/999248d1c51843e5b3b4073b7e95edd9~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=1170&h=956&s=174293&e=png&b=f1efee)
</div>

3.  **Trae 的 MCP 市场**

Trae 的 MCP 市场提供了大量 MCP 服务器，你可以直接在市场中添加。

<div align="center">
  
![image.png](https://p9-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/dcdc3bd4d0f241c6ad861bc18fb91f96~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=796&h=533&s=79167&e=png&b=202328)
</div>

4.  **社区开发的 MCP 服务器**

除了官方和聚合平台外，许多开发者和组织也在开发和共享自己的 MCP 服务器实现，可以通过 GitHub 搜索或社区论坛找到这些资源。

#### 使用现有 MCP 服务器的优势

1.  **节省开发时间**：利用现有服务器可以快速集成功能
2.  **社区维护**：许多服务器由活跃的社区维护，持续改进和更新
3.  **经过验证**：流行的服务器已被广泛使用和测试
4.  **标准化实现**：遵循协议最佳实践

如果现有服务器无法满足特定需求，再考虑开发自定义 MCP 服务器。在后续章节中，我们将详细介绍如何从头开发一个 MCP 服务器。

## MCP 传输层协议

传输层负责处理 MCP 客户端和服务器之间的实际通信。MCP 主要支持两种传输类型：STDIO 和 SSE。

<div align="center">
  
![image.png](https://p9-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/08ce77b6285b4323850c2a430142da6e~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=628&h=418&s=44309&e=png&b=ffffff)
</div>

### STDIO 传输

STDIO 使用标准输入/输出流在本地进程间传递消息，主要用于本地通信。

**工作原理**

1.  客户端启动服务器进程
2.  通过标准输入/输出流交换数据
3.  无需网络协议栈，直接通过操作系统管道机制通信

**特点与适用场景**

*   **优点**：低延迟、高安全性、无需网络连接
*   **缺点**：需要本地安装对应的环境、例如 npx 对应的 Node.js、uvx 对应的 Python 环境
*   **类比**：像面对面对话，直接、即时，但双方必须在同一个位置

**配置示例**

```json
{
  "mcpServers": {
    "file-system": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem"],
      "env": {
        "ROOT_DIR": "/Users/username/Documents"
      }
    }
  }
}
```

大家可以看到，STDIO 传输的配置中有个参数 `command`，这个参数是用来指定要启动的命令。通常为 `npx`、`uvx`。

*   `npx` 是 Node.js 生态下的一个命令行工具，和 npm 一起安装。它的作用是让你可以直接运行 npm 包中自带的可执行文件，而不需要提前全局安装这些包。比如你想运行某个工具，只需要用 `npx 工具名`，npx 会自动下载并执行，执行完后自动清理，非常方便。

*   `uvx` 是 Python 生态下的一个命令行工具。它的用法和 npx 类似，也是用来运行 Python 包中的可执行脚本。如果本地没有安装对应的包，uvx 会自动帮你安装，然后再执行。这样你就不用手动 pip install，直接用 uvx 就能运行各种 Python 工具。

如果是我们本地开发的一些工具，也可以直接使用 `node`、`python` 等命令来启动。

args 配置中的第一个参数 `-y` 是 `yes` 的缩写，在安装过程中，如果遇到需要用户确认的选项，会自动选择同意。

### SSE 传输

SSE (Server-Sent Events) 结合 HTTP 请求和 SSE 技术，实现基于网络的通信。需要注意，SSE 本质上是单向通信：服务器只能在当前已建立的 SSE 连接上，主动向客户端推送消息。客户端到服务器的消息仍然需要用 HTTP 请求。

**工作原理**

1.  客户端通过 HTTP 请求向服务器发送请求
2.  服务器通过 SSE 连接向客户端单向推送响应
3.  连接保持打开状态，允许服务器随时推送新消息

**特点与适用场景**

*   **优点**：跨网络通信、服务器可主动推送更新、基于标准 HTTP 协议
*   **单向推送**：只支持服务器到客户端的消息实时推送，客户端到服务器仍需 HTTP 请求
*   **类比**：像电话广播，服务器可以随时通知客户端，但客户端只能通过其他方式反馈

**配置示例**

```json
{
  "mcpServers": {
    "weather-service": {
      "url": "http://localhost:3000/weather-mcp",
      "headers": {
        "Authorization": "Bearer your-api-key-here"
      }
    }
  }
}
```

## 总结

本文我们一起了解了模型上下文协议 (MCP)。 我们首先回顾了传统的 Function Call 技术及其局限性。 接着，我们深入探讨了 MCP 的概念、优势以及它如何通过标准化的方式连接 AI 模型与外部工具。 我们还介绍了 MCP 的基本结构，包括客户端、服务器以及不同的传输协议如 STDIO 和 SSE。 希望通过本文，你对 MCP 有了更清晰的认识。

了解了 MCP 的基本知识后，下一节我们将介绍如何在 Trae 中使用 MCP。
