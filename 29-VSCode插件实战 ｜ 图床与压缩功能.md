在日常的文档编写和博客撰写中，图片是不可或缺的元素。但手动上传图片、获取链接再插入 Markdown 的过程繁琐且低效。本文将向你展示如何利用 AI 编程助手，为一个基于 VS Code 的 Markdown 插件增加“粘贴即上传”的功能，并将图片自动上传到 GitHub 图床。在此基础上，我们还将探讨如何进一步集成图片压缩功能，全面提升你的写作效率。

## 准备工作：创建你的 GitHub 图床

我们可以选择各大云服务商提供的对象存储服务作为图床，但对于个人使用或项目文档而言，利用免费的 GitHub 公开仓库无疑是更具性价比的选择。

### 第一步：创建 GitHub 仓库

首先，登录你的 GitHub 账户，创建一个新的 **公开（Public）** 仓库。这个仓库将专门用于存放我们上传的图片。请注意，仓库必须是公开的，否则图片链接将无法在外部访问。


![image.png](https://p1-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/13e111104e514734904908884d002127~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=1640&h=1526&s=253399&e=png&b=ffffff)

### 第二步：生成访问令牌（Token）

为了让我们的插件有权限将图片上传到仓库，需要创建一个 Personal Access Token。

访问 [GitHub Token 设置页面](https://github.com/settings/tokens)，点击 “Generate new token”，选择 “Tokens (classic)”。

为 Token 设置一个可识别的名称，并勾选 `repo` 权限范围。创建成功后，页面会显示完整的 Token，请**务必立即复制并妥善保存**，因为这个 Token 只会显示这一次，页面刷新后将无法再次查看。


![image.png](https://p1-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/72527030c37f47ba9f71431b22295c2a~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=2326&h=734&s=157141&e=png&b=ffffff)

## 图片粘贴上传功能

准备工作就绪后，我们开始着手核心功能的开发。这里我们借助 Trae IDE 内置的 AI 助手（Builder with MCP）来完成编码工作。

### 核心提示词（Prompt）

我们的目标是实现图片粘贴上传功能。在给 AI 下达指令时，需要清晰地描述需求，并考虑到未来的扩展性。

> 阶段四：图片粘贴上传功能
>
> 这是文档 @requirement\_analysis.md @technical\_architecture.md，只完成任务 @task\_breakdown.md 47-61 “阶段四：图片粘贴上传功能”的功能，不要超出范围。
>
> 这里涉及到图床服务，目前只支持 Github，你可以提供一个配置选项，便于以后扩展其它图床。


![image.png](https://p1-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/e18d045c55be4068895cb9c252acddb9~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=688&h=283&s=50571&e=png&b=212123)

### AI 执行过程

AI 接收到指令后，会分析现有代码、拆解任务，并逐步完成代码的编写，包括创建新文件、修改现有文件、添加依赖等。


![image.png](https://p6-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/41d69817739e4a42ac58b350a5597abc~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=713&h=942&s=204987&e=png&b=1c1c1e)

整个过程完全自动化，AI 完成了所有编码工作，并生成了一份功能使用说明。


![image.png](https://p6-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/0d904d80afdf45f19c66c494e69e07a6~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=1529&h=864&s=292705&e=png&b=19191b)

## 配置与实战测试

代码完成后，我们需要在 IDE 中进行配置和测试。这个插件是基于 VS Code API 开发的，因此不仅支持 VS Code，也兼容 Cursor、Trae 等所有基于 VS Code 二次开发的 IDE。

### 在 Trae IDE 中配置

1.  打开 Trae IDE 的设置界面。
    ![image.png](https://p3-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/ed16de0f7fe141ee8ebec1d74fbec439~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=1412&h=708&s=197084&e=png&b=1a1a1c)

2.  在设置中搜索关键词 `md-wx-code`，快速定位到插件的配置项。

3.  根据提示，依次填入我们准备好的 GitHub 用户名、Token、图床仓库名等信息。
    ![image.png](https://p3-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/d3ef80444fc9469fa33ceadd3e6df1a6~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=1423&h=769&s=107848&e=png&b=1a1a1c)

### 测试效果

配置完成后，我们就可以开始测试了。

1.  在任意位置复制一张图片。
2.  切换到 Markdown 文件，按下 `Cmd+V` (macOS) 或 `Ctrl+V` (Windows) 进行粘贴。

操作行云流水，图片几乎是瞬间就出现在了编辑器中，并自动转换成了 Markdown 格式的链接。


![image.png](https://p9-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/0fab77d74b0e4022b04ccb19e8a54084~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=1250&h=231&s=43314&e=png&b=1a1a1c)

为了确认图片是否真的上传成功，我们打开之前创建的 GitHub 仓库查看。可以看到，图片已经按照我们设定的路径成功上传到了 `images` 文件夹下。


![image.png](https://p3-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/d37eb4dc233048c593a82e49d77fe6bf~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=2188&h=824&s=130440&e=png&b=ffffff)

## 进阶：集成图片压缩功能

通过以上步骤，我们已经拥有了一个高效的图片处理流程。但对于追求极致性能和加载速度的场景（如公共博客），图片大小是关键。因此，在上传前对图片进行无损或有损压缩，是非常有必要的。

接下来，我们将继续借助 AI，为这个功能增加一个“前置处理”步骤：在图片上传到 GitHub 之前，自动调用压缩服务对图片进行处理。

### 第一回合：当 AI 陷入困境

我们很自然地会想到直接向 AI 下达指令。

**提示词**：“图片上传之前先对图片做一个无损压缩”


![image.png](https://p9-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/dca8b37e92ec45e2a3d39558119bf935~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=700&h=687&s=151086&e=png&b=1c1c1e)

然而，这次实现过程并不顺利。AI 在执行过程中遇到了问题，并陷入了反复修复同一个错误的循环中。尽管我们根据错误日志不断反馈，但 AI 似乎无法找到问题的根源。


![image.png](https://p6-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/ed5738de2b6b4350b3a00678b510e594~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=701&h=961&s=215726&e=png&b=1e1e21)
![image.png](https://p9-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/04168ed0efd44e9eb562539e93c185fc~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=706&h=605&s=147695&e=png&b=202023)
![image.png](https://p6-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/7daa4105fbc94a018891d2eae2917d6e~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=690&h=431&s=97698&e=png&b=1b1b1d)

这种情况说明，对于稍微复杂的、需要技术选型的任务，直接给出模糊指令可能会让 AI “陷入困境”。对于开发者来说，此时手动介入或许更高效。但本教程旨在探索如何最大化地利用 AI 解决问题，因此我们换一种思路。

### 第二回合：引导 AI 进行“思考”

我们放弃了上面的修改，开启一个全新的 AI 对话。这次，我们调整了与 AI 的沟通策略，不再是直接命令，而是引导它先做方案设计。

**提示词**：“图片上传之前先做一个无损压缩，这样可以减少图片大小，请先选择一个最佳的压缩方案，再进行开发”

![image.png](https://p1-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/da201330d8814da780cf6796a6f008b2~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=699&h=195&s=26401&e=png&b=222224)

这个小小的改变带来了显著的效果。AI 没有立即开始编写代码，而是首先调用提供的工具（MCP）去搜索和分析当前流行的图片压缩库，进行技术选型。


![image.png](https://p6-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/2cf3cae619ee449f92e8bea53a7c5f35~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=717&h=1082&s=209085&e=png&b=1d1d1f)
![image.png](https://p6-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/3b4f78988e6044b082f65462b1d4a250~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=697&h=1089&s=197097&e=png&b=1d1d1f)

在确定了最佳方案（使用 `sharp` 库）后，AI 才开始编码，并成功实现了功能。它不仅添加了压缩逻辑，还在 `package.json` 中增加了相关的配置项，允许用户自定义压缩质量和触发压缩的文件大小阈值。


![image.png](https://p1-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/77462d96224c446086b9ab89b240a474~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=707&h=1016&s=202656&e=png&b=1a1a1c)

我们可以在编辑器的设置中方便地修改这些选项。


![image.png](https://p1-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/95acef8f6f8d42fab4287c0d68530a33~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=936&h=781&s=108423&e=png&b=1c1c1e)

### 最后的调试与修复

功能开发完成后，我们立即进行测试。将一张图片粘贴到 Markdown 文件中，却发现图片上传失败了。打开开发者工具控制台，我们看到了报错信息。


![image.png](https://p6-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/93b4fa95a9b748c58e1ba6581ea4bb68~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=1116&h=525&s=339788&e=png&b=fcf7f7)

这是开发过程中的常见情况。我们把错误信息截图发给 AI，并给出清晰的修复指令，同时要求它将之前单独生成的文档合并到项目主 `README.md` 中，保持文档的统一性。

**提示词**：“压缩失败，根据错误日志查找原因，进行修复，文档不要单独写一个文件，请写入 README 文件中”


![image.png](https://p1-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/c54e4e0cd8e948968a261c1ba92ed17e~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=707&h=841&s=211860&e=png&b=1e1e21)

AI 很快定位到了问题（输入和输出使用了相同的文件路径），并进行了修复。


![image.png](https://p9-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/cf4f717a862d47359433d27e688c4157~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=703&h=985&s=203902&e=png&b=1a1a1c)

### 验证最终效果

现在，我们来进行最终的验证。我们从 Trae 官网截取一张图片，其原始大小为 931 KB。


![image.png](https://p1-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/83f6ffec97364619b33fd789e04d7dd7~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=1522&h=362&s=73182&e=png&b=f6f6f6)

将其复制并粘贴到编辑器中。


![image.png](https://p9-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/da93f4a8f40c4729a125d5ea24c7bce7~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=1449&h=498&s=217668&e=png&b=1a1a1c)

上传成功后，我们去 GitHub 仓库查看，发现图片大小已经变成了 275 KB，压缩率达到了 70% 以上，效果非常显著！

![image.png](https://p6-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/15c3329d293a4b1299310e78c2ce4bd0~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=2216&h=1518&s=998721&e=png&b=1a1b1c)

至此，我们的图片粘贴、压缩、上传功能全部开发完成。

## 同步更新项目文档

由于图片压缩功能是我们在初始需求之外后期增加的，为了保持项目文档的完整性和时效性，我们需要将这一变更同步更新到项目的需求和技术架构文档中。这同样可以交给 AI 来完成。

**提示词**：“将当前增加的功能同步更新到 docs 需求文档和技术架构文档中”


![image.png](https://p1-juejin.byteimg.com/tos-cn-i-k3u1fbpfcp/0b4916f8573b49c6b9108db87f824bf9~tplv-k3u1fbpfcp-jj-mark:0:0:0:0:q75.image#?w=707&h=775&s=144490&e=png&b=1c1c1e)

AI 会自动读取相关文档，理解新增功能，然后将对应的需求描述和技术实现方案补充到文档的合适位置。保持文档与代码的同步，是良好项目管理的重要一环。

## 总结

本节我们增加了图片粘贴上传至 GitHub 图床以及自动压缩的功能。我们不仅完成了从需求提出、AI 编码到配置测试的全过程，还特别探讨了与 AI 协作的不同策略：当面对复杂任务时，引导 AI “先思考、再开发”比直接下达命令更有效。
