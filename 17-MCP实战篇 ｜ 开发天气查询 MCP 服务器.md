Model Context Protocol (MCP) 是一种允许大语言模型 (LLM) 与外部工具和服务交互的规范。Trae 是一款 AI 助手。我们可以利用 Trae 的 AI 辅助编程能力，结合 MCP 快速开发一个天气查询服务器。这个服务器能让 Trae 获取实时天气信息。本文将介绍开发这样一个服务器的完整过程。

## 1. 申请高德天气 API

我们需要一个天气数据源。高德开放平台提供了天气查询 API。这个 API 可以获取中国多个城市的天气信息。

首先，你需要访问高德开放平台的官方网站。然后，注册一个开发者账号。

进入[高德开放平台的控制台](https://console.amap.com/dev/key/app)。

接下来，创建一个新应用。创建应用后，添加一个 API Key。这个 Key 非常重要。它是调用天气 API 的凭证。后续的 API 请求都需要使用这个 Key。


![image.png](https://p9-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/dc53a60596614f3f8270299349af19b7~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=2558&h=966&s=201810&e=png&b=89898a)

打开高德天气 API 的[文档](https://lbs.amap.com/api/webservice/guide/api/weatherinfo/)。

高德天气 API 支持查询实时天气和天气预报。它通常需要城市编码 (adcode) 作为参数。你可以从高德的城市编码表中获取这些编码。

一种是[下载高德城市编码表](https://lbs.amap.com/api/webservice/download)。但高德的编码表会不定期更新（更新的频率不会太大），对于服务来说，不要硬编码在代码里，建议通过 API 定期获取最新数据缓存到自己的应用中。


![image.png](https://p6-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/a3cf3df1a8174b0e9c79677cebfb009f~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=963&h=635&s=105588&e=png&b=fcfcfc)

我们这里不需要整的很复杂，我就直接下载 Excel 文件使用。

先做个接口测试。例如，北京的城市编码为 `110000`。根据 API 文档，请求 URL 为：

    https://restapi.amap.com/v3/weather/weatherInfo?key=你的 API Key&city=110000

这是一个 GET 请求。可以直接在浏览器地址栏中打开，测试数据是否正确。


![image.png](https://p3-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/7ec3b668f219418f96b1c10397aafa81~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=832&h=482&s=48175&e=png&b=1b1b1b)

### 将城市编码表转换为 JSON 文件

高德城市编码表是 Excel 文件，需要转换为 JSON 文件。

创建一个项目 `trae-convert-excel-to-json`，将高德城市编码表 Excel 文件放入其中。

用 Trae 编辑器打开，在右侧 AI Chat 窗口输入以下提示词内容：

    用 Node.js 写个脚本，将 Excel 文件 AMap_adcode_citycode.xlsx 转为 JSON，只需要保留城市名称和 adcode

![image.png](https://p6-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/f7416dd5bd5e47c2b64bc68c70ca7757~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=746&h=341&s=65957&e=png&b=1c1e22)

生成的 `city_adcode.json` 文件是我们需要的内容，后续会用到。


![image.png](https://p1-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/90243c949e1d4a17a7742175158f3589~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=726&h=686&s=99937&e=png&b=1a1c1f)

用 AI 做这种工具类代码，真是太方便了。

## 2. 使用 Trae AI 辅助编程实现 MCP 服务器

MCP 服务器的核心是提供工具。这些工具能被 LLM (如 Trae 内的语言模型) 调用。我们将创建一个 Node.js MCP 服务器。这个服务器会提供一个查询天气的工具。

### 2.1 使用 Trae AI 辅助编码

MCP 官方在文档 [For Server Developers](https://modelcontextprotocol.io/quickstart/server) 中介绍了如何开发一个 MCP 服务器，并提供了 TypeScript、Python 等语言的编写示例。

AI 时代，这种事没必要再亲力亲为，交给 AI 来完成。MCP 官方也介绍了[如何使用大模型 Claude 来加速 MCP 开发](https://modelcontextprotocol.io/tutorials/building-mcp-with-llms)。

并提供了一个大模型可以识别的 txt 文件 [llms-full.txt](https://modelcontextprotocol.io/llms-full.txt)，但这个文件包含了很多内容，不只 MCP 服务器。

在开始之前，需要先收集一些必要的文档，以便让 AI 理解我们的需求和要做的事情。

*   [TypeScript SDK README 文档](https://github.com/modelcontextprotocol/typescript-sdk/blob/main/README.md)
*   [For Server Developers](https://modelcontextprotocol.io/quickstart/server)
*   [高德天气 API 文档](https://lbs.amap.com/api/webservice/guide/api/weatherinfo/)
*   [llms-full.txt](https://modelcontextprotocol.io/llms-full.txt)

以下是我的提示词内容：

    构建一个 MCP 服务器，需求如下：

    1. 提供一个工具：获取所有城市编码列表，数据源是 `city_adcode.json`  文件，直接将数据返回就行了。
    2. 提供一个工具：根据城市编码查询天气预报，你只需要返回数据结构，不需要做最终的内容拼接。
    3. 查询天气预报请调用高德天气 API。
    4. 使用 TypeScript 语言。
    5. 代码要简洁，易读，易维护。要适当添加注释。
    6. 根据 MCP 工具的实现规范，定义每一个工具的名称、描述（用中文写，一定要写），参数 Schema 通常会使用 zod 这个库，也需要清晰描述 Schema 每个参数的含义，因为大模型最终需要根据每个工具定义的描述信息来调用匹配的工具

    请一定认真阅读以上需求，并严格遵守。实现过程中请一定参考以下文档：

    * TypeScript SDK README 文档 https://github.com/modelcontextprotocol/typescript-sdk/blob/main/README.md
    * MCP 官方文档 https://modelcontextprotocol.io/docs/overview
    * 高德天气 API 文档 https://lbs.amap.com/api/webservice/guide/api/weatherinfo/
    * llms-full.txt https://modelcontextprotocol.io/llms-full.txt
    * tool 的参数定义示例：server.tool(
        "add", // tool 的名称
        '添加', // tool 的描述
        { a: z.number().describe('参数描述'), b: z.number().describe('参数描述') },
         async ({ a, b }) => {}
       );

创建一个项目 `trae-weather-mcp-server`，用 Trae 编辑器打开，在右侧 AI Chat 窗口输入以上提示词内容。

将 `city_adcode.json` 文件放入项目根目录下，并拖动到右侧 AI Chat 窗口。


![image.png](https://p1-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/a78245eb72a54070b7a74f94aba209e0~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=851&h=1071&s=253669&e=png&b=2a2d34)
以下为生成过程。

![trae-weather-mcp-server-result.gif](https://p6-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/2b0faab6007748ac8e76a3110b0787e3~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=714&h=376&s=1692808&e=gif&f=100&b=181a1e)


AI 生成的代码我大致看了下，API Key 应该放到环境变量中，发现以下地方需要修改：


![image.png](https://p1-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/953ce080f7f943b0b31a75c7c65102f0~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=1737&h=271&s=100540&e=png&b=1a1c1f)

修改后的 API Key 已经放到环境变量中了，还给我们提供环境变量的使用方式。


![image.png](https://p1-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/85edaddb6b2549fabd6721c98c06a441~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=2481&h=943&s=328624&e=png&b=1c1e22)

注意，环境变量的配置入口是在 MCP 客户端，或者说集成了 MCP 客户端的应用中。如果使用了 `@modelcontextprotocol/inspector` 进行调试时为了方便可以在项目根目录下建一个 `.env` 文件，将环境变量写入其中，这样也是可以生效的。


![image.png](https://p6-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/690c46e55788473fa8a042f998d1e6bc~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=994&h=346&s=47735&e=png&b=17191c)

**启动 MCP 服务器**

编写完服务器代码后，我们需要安装依赖并启动它。安装依赖：`npm install`。

运行服务器：`npm run dev`。看起来有点问题，将错误丢给 Trae，让它修复。


![image.png](https://p1-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/9e809774634945e6a4fac3a63edd1126~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=1600&h=580&s=129338&e=png&b=1a1c20)

再次运行 `npm run dev`，现在是成功的，我们执行 `npm run build` 编译代码。编译后的 `dist/index.js` 文件是后续 MCP 服务器启动的入口文件。


![image.png](https://p1-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/101bc7e07c7947d595a725be6eaf9aec~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=802&h=169&s=17836&e=png&b=17191c)

## 3. 使用 @modelcontextprotocol/inspector 调试

`@modelcontextprotocol/inspector` 是一个官方提供的 MCP 开发工具，允许开发者查看服务器暴露的 schema (包括工具定义、参数等)。它还允许开发者手动调用这些工具。这样我们就能在没有客户端的情况下测试服务器逻辑。

**安装和启动 Inspector**

你可以通过 npm 全局安装 Inspector：

```bash
npm install -g @modelcontextprotocol/inspector
```

安装完成后，如果你的 MCP 服务器通过标准输入输出 (stdio) 运行，你可以这样启动 Inspector：

```bash
mcp-inspector node dist/index.js
```


![image.png](https://p6-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/68884f9abd304d76b746c3557ee6548f~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=874&h=132&s=23903&e=png&b=181a1d)

启动成功后，访问 <http://127.0.0.1:6274> 查看 Inspector 界面，点击 Connect 按钮，链接 MCP 服务器。

说明下这个环境变量，如果在这里配置，每次刷新页面后，需要重新配置。使用 inspector 工具调试时建议在 MCP 服务器根目录配置。


![image.png](https://p3-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/72539f40e4d64a179e228922cafe64ad~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=867&h=1004&s=67897&e=png&b=060c16)
**主要功能**

*   **查看服务器工具列表**: Inspector 会显示服务器提供的所有工具。它还会显示每个工具的描述、参数及其类型。这有助于确认服务器是否按预期定义了工具。
*   **手动调用工具**: 你可以直接在 Inspector 界面中选择一个工具。然后，填写参数并执行它。Inspector 会显示工具返回的结果或发生的任何错误。这个功能对于逐个测试工具非常方便。
*   **检查请求和响应**: Inspector 会记录所有通过它的 MCP 消息。你可以查看发送到服务器的原始请求和服务器返回的响应。这对于诊断通信问题很有帮助。


![image.png](https://p9-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/acd66bb9ec5c45d8b6b154b265afa139~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=1878&h=1231&s=176835&e=png&b=060c16)
![image.png](https://p1-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/5e656a1f97c949ab88920382450d44c0~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=1544&h=690&s=80121&e=png&b=060c16)

使用 Inspector 可以大大简化天气服务器的调试过程。我们可以在 Trae 集成前确保每个工具都能正常工作。

## 4. 集成到 Trae 中使用

当天气 MCP 服务器开发完成并通过 Inspector 调试后，我们就可以将它集成到 Trae 中了。这样 Trae 就能利用这个服务器查询天气了。

**配置 MCP 服务器**

MCP 服务器配置信息如下，文件地址要写全。

```json
{
  "mcpServers": {
    "weather-mcp-server": {
      "command": "node",
      "args": [
        "/Users/ai/Desktop/ai/trae/trae-weather-mcp-server/dist/index.js"
      ],
      "env": {
        "AMAP_API_KEY": "填写你的 API Key"
      }
    }
  }
}
```

这个配置告诉 Trae：

1.  有一个名为 `weather-mcp-server` 的 MCP 服务器。
2.  启动它需要执行 `node /Users/ai/Desktop/ai/trae/trae-weather-mcp-server/dist/index.js` 命令。
3.  它通过标准输入输出 (stdio) 与 Trae 通信。


![image.png](https://p3-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/e9beb87af2fa440ea61da596a04ba313~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=1084&h=849&s=100180&e=png&b=212227)

保存配置文件后，可能需要重启 Trae 使配置生效。

**在 Trae 中通过自然语言查询天气**

集成完成后，Trae 应该能够识别何时使用这个新的天气工具。例如，当用户问 Trae："苏州今天天气怎么样？"

1.  Trae 的语言模型会分析这个问题。
2.  它会发现 `weather-mcp-server` 服务器与该问题相关。
3.  Trae 会通过 MCP 调用工具 `get_city_adcodes` 方法，获取城市编码列表，找到苏州的编码，然后调用工具 `get_weather_forecast` 方法，获取天气预报。
4.  服务器将格式化后的天气信息返回给 Trae。
5.  Trae 接收到信息。然后，它会用自然语言将天气情况告诉用户。


![image.png](https://p3-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/f5b03654b2d44e7293bd2c47b9d9b94a~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=850&h=938&s=129708&e=png&b=191b1f)

**优势**

通过这种方式，我们成功扩展了 Trae 的能力。Trae 现在可以提供实时的天气信息了。这是直接调用通用 LLM API 通常无法做到的。

***

## 5. MCP 服务器核心逻辑讲解

基于我们实际开发的天气 MCP 服务器代码，让我们深入了解 MCP 服务器的核心逻辑和实现细节。

### 5.1 MCP 服务器基础架构

**核心依赖和初始化**

```typescript
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";

// 创建 MCP 服务器实例
const server = new McpServer({
  name: "weather-mcp-server",
  version: "1.0.0"
});
```

MCP 服务器的核心是 `McpServer` 类。它负责处理与客户端的通信协议。`StdioServerTransport` 实现了基于标准输入输出的传输层。这种方式让服务器可以通过命令行启动，并与客户端进行数据交换。

**数据类型定义**

```typescript
interface CityAdcode {
  city: string;
  adcode: string | number;
}

interface WeatherResponse {
  status: string;
  count: string;
  info: string;
  infocode: string;
  forecasts: Array<{
    city: string;
    adcode: string;
    province: string;
    reporttime: string;
    casts: Array<{
      date: string;
      week: string;
      dayweather: string;
      nightweather: string;
      daytemp: string;
      nighttemp: string;
      daywind: string;
      nightwind: string;
      daypower: string;
      nightpower: string;
    }>;
  }>;
}
```

TypeScript 接口定义确保了数据结构的类型安全。这些接口描述了城市编码数据和高德天气 API 的响应格式。

### 5.2 工具定义和实现

**工具1：获取城市编码列表**

```typescript
server.tool(
  "get_city_adcodes",
  "获取所有城市的编码列表，包含城市名称和对应的行政区划代码",
  {},
  async () => {
    const cityAdcodes = loadCityAdcodes();
    
    return {
      content: [{
        type: "text",
        text: JSON.stringify(cityAdcodes, null, 2)
      }]
    };
  }
);
```

这个工具的核心逻辑：

1.  **工具名称**：`get_city_adcodes` - 这是客户端调用时使用的标识符
2.  **工具描述**：用中文描述工具的功能，帮助 LLM 理解何时使用这个工具
3.  **参数 Schema**：空对象 `{}`，表示这个工具不需要参数
4.  **执行函数**：异步函数，返回标准的 MCP 响应格式

**工具2：查询天气预报**

```typescript
server.tool(
  "get_weather_forecast",
  "根据城市编码查询天气预报信息，返回未来几天的天气数据",
  {
    adcode: z.string().describe("城市的行政区划代码，例如：110000（北京市）")
  },
  async ({ adcode }) => {
    // 实现逻辑
  }
);
```

这个工具展示了更复杂的参数处理：

1.  **参数验证**：使用 `zod` 库定义参数类型和描述
2.  **参数解构**：从函数参数中解构出 `adcode`
3.  **错误处理**：完整的异常捕获和错误信息返回

### 5.4 外部 API 集成

**HTTP 请求处理**

```typescript
const apiUrl = `https://restapi.amap.com/v3/weather/weatherInfo?city=${adcode}&key=${apiKey}&extensions=all`;

const axiosConfig = {
  timeout: 15000 // 15秒超时
};

const response = await axios.get(apiUrl, axiosConfig);
const weatherData: WeatherResponse = response.data;
```

关键实现细节：

1.  **URL 构造**：动态拼接 API 请求地址
2.  **超时设置**：防止请求无限等待
3.  **类型断言**：确保响应数据符合预期格式

### 5.5 服务器启动和连接

**主函数实现**

```typescript
async function main() {
  try {
    const transport = new StdioServerTransport();
    await server.connect(transport);
    console.error("Weather MCP Server 已启动");
  } catch (error) {
    console.error("启动服务器失败:", error);
    process.exit(1);
  }
}

// 条件启动
if (import.meta.url === `file://${process.argv[1]}`) {
  main().catch(console.error);
}
```

启动逻辑的关键点：

1.  **传输层初始化**：创建标准输入输出传输实例
2.  **服务器连接**：将服务器与传输层连接
3.  **条件启动**：只有直接运行文件时才启动服务器
4.  **错误处理**：启动失败时优雅退出

### 5.6 MCP 协议核心特性

**标准化响应格式**

所有工具都返回统一的响应格式：

```typescript
return {
  content: [{
    type: "text",
    text: JSON.stringify(data, null, 2)
  }]
};
```

这种格式确保了：

1.  **协议兼容性**：符合 MCP 规范要求
2.  **数据结构化**：使用 JSON 格式便于解析
3.  **可读性**：格式化输出便于调试

通过这种架构，我们可以轻松扩展更多工具，为 AI 助手提供丰富的外部能力。

## 总结

本文介绍了如何使用 Trae AI 辅助编程。我们开发了一个基于 Node.js 的 MCP 天气查询服务器。这个服务器使用高德天气 API 作为数据源。我们还讨论了如何使用 `@modelcontextprotocol/inspector` 进行调试。最后，我们探讨了如何将这个服务器集成到 Trae 中，使其能够响应用户的天气查询。

大家如有一些想法，是当前 MCP 服务器所没有的，也可以文中的讲解方法，自己写一个 MCP 服务器，接入到 Trae 中使用。
