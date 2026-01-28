Trae 国际版在 v1.3.1 版本支持了 MCP 协议。在 Trae 的智能体中配置并使用 MCP 服务器，让 AI 助手能调用它们来完成任务，例如：

1.  读写你电脑上的文件
2.  搜索网络信息
3.  运行命令
4.  使用数据库
5.  使用各种工具

这样 AI 助手就不只是看懂你的代码，还能帮你做很多事情。

## 配置系统环境

Trae 的 MCP Server 只支持 Tools 一种类型，支持三种传输协议：stdio、SSE、Streamable HTTP 传输。

而 stdio 传输协议，根据不同的 MCP Server 不同，需要依赖一些环境。

为确保正常启动 MCP Server，你可能需要安装：

*   npx：依赖于 Node.js，版本需大于等于 18。
*   uvx：基于 Python 的快速执行工具，需手动安装。

## 配置 MCP Server

Trae 默认的智能体 Builder 是不支持 MCP 的。需要使用 Builder with MCP 智能体或创建自定义智能体来使用 MCP 协议。


![image.png](https://p6-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/24cfe709b30f4ac7a01b38002032ab30~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=753&h=328&s=41517&e=png&b=24262b)

点击上图的 Builder with MCP 智能体，在弹出的窗口中点击 "前往添加" 按钮。这个弹窗也有提示："如无需使用 MCP，可使用 @Builder"。


![image.png](https://p1-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/d23b584e2d1e4102822bea47ac5d2cf6~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=728&h=319&s=47345&e=png&b=191b1e)

随后打开的是 MCP 服务器列表，已添加的 MCP 服务器会显示在列表中。

如下看到的是一个空的列表，点击 "+" 添加 MCP Servers 按钮，可以添加 MCP 服务器。

![image.png](https://p9-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/bd7260b29e124556a63e18094eda6de3~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=749&h=241&s=16646&e=png&b=181a1d)

还是一种方式是在 AI 对话窗口的右上角，点击齿轮形状的设置图标 > MCP，打开 MCP 服务器列表。


![image.png](https://p6-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/ebf9bb778eb949e6becad4077a86f65e~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=755&h=208&s=31208&e=png&b=1f2126)

### 方式一：从市场添加

MCP 市场中提供了社区热门的 MCP Server，从列表中找到所需的 MCP Server，然后点击右侧的 + 按钮。


![image.png](https://p3-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/8d3bd606948b485b89053e62da2aa8a6~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=732&h=516&s=72020&e=png&b=202328)

Trae 将 MCP 服务器分为两种类型：

*   普通 MCP 服务器
*   标为"轻松配置"的 MCP 服务器

标为 "轻松配置" 的 MCP 服务器，Trae 会自动配置好环境，如果有些需要你配置的，会提示你输入配置信息，这种类型的可通过交互的形式直接添加到项目中。

例如，Puppeteer 的 MCP 服务器，无需填写信息，直接点击 "确认" 按钮即可。


![image.png](https://p9-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/383df10b08484fdbaaaa373d019bf5a1~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=719&h=735&s=102233&e=png&b=1a1b1f)

例如，Github 的 MCP 服务器，需要你填写 Github 的 Personal Access Token，然后点击 "确认" 按钮即可。


![image.png](https://p1-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/81cf8afedcdb4e159d9ba41201b5b887~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=746&h=634&s=107766&e=png&b=1d1e22)

标为 "普通 MCP 服务器" 的 MCP 服务器，需要你手动配置。

例如，选择 filesystem 的 MCP 服务器，Trae 体验比较的地方是你不需要在打开网页进行搜索，而是直接在 Trae 中点击 "介绍页面" 按钮，即可在左侧的 Webview 中看到介绍页面。

![image.png](https://p3-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/bfb147798682421ba9e7788f3cb07ad5~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=649&h=421&s=37825&e=png&b=2b2d33)

根据介绍页面，你可以了解到这个 MCP 服务器需要哪些配置信息，将这些配置信息粘贴到输入框中进行修改，然后点击 "确认" 按钮即可。

这种如果看完不知道怎么配置的，也可以直接在 Trae AI 窗口中进行提问。

![image.png](https://p1-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/6691f9fb5b104d128200c1d0fea2f5ad~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=1549&h=809&s=207944&e=png&b=1d1f23)

添加配置后在 Trae MCP 服务器列表中可以看到刚刚添加的 MCP 服务器。点击展开按钮可以看某个 MCP 服务器提供的工具。

![image.png](https://p3-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/45f9c1e95f7543aea27a67f16cec5aed~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=780&h=481&s=52100&e=png&b=24272c)

这里你是否好奇，为什么 Trae 能解析到 MCP 服务器提供的工具？主要还是大家都是按照 MCP 协议来实现的，在接下来一章等我们实现一个 MCP 服务器后，你应该会明白这里的细节。

还有一个细节是 MCP 服务器默认添加到 Builder with MCP 智能体中，如果需要添加到其他智能体，可以点击右侧的 "➕" 号按钮，选择需要添加的智能体。


![image.png](https://p3-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/b45c7831bb5043fcae81b499486759f7~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=747&h=303&s=28930&e=png&b=1d1f23)

### 方式二：手动配置

如果在市场中无法找到想要的 MCP Server，或想使用自己开发的 MCP Server，则需要手动配置。

在 MCP 市场点击 "手动配置" 按钮，打开手动配置弹窗页面，输入 JSON 配置信息。在后续手动开发 MCP 服务器时，我们会详细讲解这个配置。


![image.png](https://p6-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/c2f71436fc5f432d9bc8653d03e6c720~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=770&h=914&s=131854&e=png&b=1a1b1f)

## 管理 MCP Server

你可以编辑或删除 MCP Server。在 MCP 服务器列表中，点击服务器右侧的设置图标可以进行管理操作。


![image.png](https://p3-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/810f89b87425443b90248daa8c359628~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=755&h=247&s=22352&e=png&b=1a1c20)

MCP 有许多服务器实现，下面介绍几个简单易懂的例子：

## MCP 案例：Playwright 服务器

Playwright MCP 服务器为 Trae 提供了强大的浏览器自动化能力，让 AI 助手能够直接操作网页、截图和执行 JavaScript。这对于网页测试、数据抓取等任务特别有用。

### 主要功能：

1.  **浏览器自动化**
    *   控制真实浏览器进行网页交互
    *   支持多种浏览器（Chrome、Firefox、Safari）
    *   可执行点击、输入、滚动等操作

2.  **网页截图**
    *   捕获整个页面或特定元素的截图
    *   支持多种图片格式

3.  **JavaScript 执行**
    *   在页面上下文中执行 JavaScript 代码
    *   获取页面元素和数据

### 在 Trae 中配置：

打开 Trae 的 MCP 市场，搜索 “Playwright”，即可看到 Playwright 的 MCP 服务器。点击名称 “Playwright” 进入该 MCP 服务器的介绍页面。

找到 npx 命令相关配置，点击复制。


![image.png](https://p3-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/9dc57691cc774c74be10591053ef5ce6~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=1059&h=466&s=68116&e=png&b=1b1d21)

右侧点击 "+" 按钮添加，将上面复制的 npx 命令粘贴到输入框中，然后点击 "确认" 按钮。


![image.png](https://p9-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/4d05e5ddaecd43ef990d5d0cabea736c~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=678&h=866&s=68502&e=png&b=181a1d)

随后在 MCP 服务器列表看到如下信息，表示添加成功。


![image.png](https://p6-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/30d76f14a8ad4f56ad4b3b38f56dc33d~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=674&h=680&s=84677&e=png&b=282c32)

### 1. **网页数据抓取**

在 Trae 的 AI 对话窗口中输入以下提示词

    请帮我从 https://www.trae.ai/ 抓取产品信息，包括：
    1. 产品名称和价格
    2. 产品特点和优势
    3. 将结果整理成表格形式

    使用 MCP

注意，智能体这里选择 @Builder with MCP。我在提示词的最后加了一句 “使用 MCP”，原本我是希望 Trae 能自动识别并调用 MCP 服务器，但有时会识别不出来。如果你清楚你本次的任务需要使用 MCP 服务器，但 Trae 没有识别到的，可以像我这样提示。


![image.png](https://p1-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/7e1f9b97ef954635b6655531f938aeaa~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=752&h=417&s=45984&e=png&b=191b1e)

AI 助手会使用 Playwright 访问网页，抓取信息并整理成表格。

在执行过程中，可以看到 Trae 会调用 Playwright 服务器，期间进行了多次工具调用，来获取页面产品信息。


![image.png](https://p6-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/cdca99c8ecd244cdb136c453cf28bedb~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=768&h=985&s=155338&e=png&b=23252b)

期间有次是打开 Trae 的官网，然后截图，这个截图默认会保存用户的目录下。MCP 工具会提示在哪个目录下保存截图。

下图左侧是 MCP 工具打开的浏览器窗口，可看到还有滚动条，这些都是 MCP 工具调用 Playwright 服务器打开的浏览器窗口。不需要我们手动操作。

右侧是完整的页面截图，可以看到页面中所有内容。


![image.png](https://p6-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/0f7ade1a6d6141bb89d6cb8c3ad1643f~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=2019&h=1297&s=1450833&e=png&b=15171b)

最后是根据 MCP 工具获得的产品信息，Trae AI 助手会根据这些信息生成表格形式的数据。


![image.png](https://p9-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/13dae038064f427e9f66fa207e95d3d2~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=744&h=890&s=171081&e=png&b=17191c)

整个过程一气呵成，非常流畅。

### 2. **自动化测试**

在 Trae 的 AI 对话窗口中输入：

    请帮我测试掘金网站的插件页面：
    1. 打开 https://juejin.cn/
    2. 点击顶部导航栏的"插件"按钮
    3. 等待页面加载完成
    4. 截图并保存到当前目录
    5. 检查页面是否包含"插件"相关的内容

AI 助手会执行这些步骤，借助 MCP 工具，可以打开浏览器点击页面进行跳转，并给出测试结果和截图。


![image.png](https://p3-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/9519e4aa865749529ee0754718ad0b8b~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=763&h=1065&s=147549&e=png&b=25282e)

![image.png](https://p6-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/f6e2a634acab4de4bd14927f18b66d91~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=754&h=444&s=79541&e=png&b=1a1c20)

这些例子展示了如何在 Trae 中使用 MCP 服务器来增强 AI 助手的能力。通过配置和使用这些服务器，AI 助手可以完成更多复杂的任务，帮助我们提高工作效率。

## 免责声明

Trae 在 MCP 文档中有这样一句描述：

> MCP Server 由第三方构建和维护。Trae 不审查或认可这些服务器，并且不对其行为、任何 MCP Server 调用失败或它们返回的数据承担任何责任。部分 MCP Server 也可能因相关法律法规、网络限制、或服务器自身的访问策略，在你所在的国家或地区无法访问或使用。Trae 无法控制这些因素，亦无法保证你所在国家或地区对这些服务器的可用性或功能性。你在尝试使用这些服务器时，应自行确保遵守当地法律法规。

这句话的意思是，MCP 服务器由第三方构建和维护，就像 Node.js 中的 NPM 生态一样，有时我们无法控制这些第三方 MCP 服务器的行为，目前只是一种君子协议，默认大家都是遵守的，不会去滥用。相信随着 MCP 技术的发展，会越来越完善。
