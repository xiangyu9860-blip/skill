---
name: stickman-advanced
description: 制作或修改火柴人历史故事、科普和假想情境竖屏动画，使用二维卡通角色、Blender 三维场景、中文或英文旁白、动态字幕和视频质检。适用于需要完整短视频或已有此项目修改的任务。
license: MIT
metadata:
  version: "1.0.0"
---

# 火柴人故事动画

按用户指定的题材、语言和时长制作可编辑工程与视频。默认中文交流、普通话旁白、简体字幕、约60秒、1080×1920、30fps。用户选择优先；英文继续使用原有路径。此技能不绑定 Claude、Codex、WorkBuddy 或某个模型供应商。

## 工作环境

1. 将本技能内 `scripts/studio/` 完整复制到用户工作区的独立项目目录，后续命令的工作目录均为该副本。不要直接在已安装的技能目录产生模型、配置或视频。保留 `kit/` 与 `examples/` 的相对位置。
2. 检查本机可用 Python、Blender、字体、文件权限、网络与渲染资源。使用宿主现有工具，不要求固定工具名、环境变量、MCP 或子 Agent。没有命令执行能力时只能交付脚本和分镜，明确未生成视频。
3. 首次安装、缓存路径、WorkBuddy 导入和离线环境见 [接入与环境](references/integration.md)。先读该文档，再决定是否运行 `python kit/setup.py --language zh-CN`。该命令下载第三方依赖与大模型并写入本地缓存；遵循宿主权限要求。已有 Python 和环境时直接复用。不要从旧指南推断允许改动宿主配置。

## 制作流程

1. **选题与事实。** 对照 `kit/art_v3b/SOURCES.md` 检查可用美术。内置画包适合约1900年的欧洲城镇；中国历史、现代城市等需要额外素材或程序化搭景，不能只改旁白就假装场景符合。真事逐条查证并存为 `story/sources.md`；假想情境清楚标记。没有联网能力时使用用户提供的来源，标记待核查内容。
2. **脚本。** 创建 `story/script.json`，先写开场异常事件，再交代背景、转折、原因与结尾。中文模式先读 [中文与配音协议](references/chinese.md)，使用模板 `templates/script.zh-CN.json`。不要将英文198～238词或英文每分钟单词数套用中文。以试读和实际音频时长调整，用户未指定时建议约220～320个中文字/分钟，混合英文按独立单词计数。
3. **角色和声音。** 参考 `examples/shoemaker/cast.json` 设计角色，用 `kit/chars.py story` 和需要时 `kit/chars_art2.py story` 生成。运行 `python kit/voice.py story`，得到 `voice.wav`、`timing.json`。中文使用支持普通话的模型与声线；也可逐句导入用户录音或任意可用 TTS 产物。不要悄悄把英文声线当中文配音，也不要未经说明上传用户音频。
4. **场景与动画。** 阅读 [制作技术指南](references/production-guide.md) 中第6节及后续镜头、光照、场景 API；查阅示例 `scene.py`、`scene_v3b.py` 与 `kit/studio.py`，编写 `story/scene.py`。中文用 `T.line(i)` 或单字时间戳定位事件；重复字用 `n` 或 `after` 消歧，不直接查询一个尚未聚合的多字词。
5. **先预览。** 使用 `kit/env.json` 中的 Blender 绝对路径运行：`BLENDER -b --factory-startup --python kit/render.py -- story --stills auto --v3b`。这里 `BLENDER` 是命令说明中的占位符，必须替换为实际路径，不是某个平台工具。PowerShell 调用带空格路径时使用 `&`。查看开场、转折和结尾静帧，修复穿模、贴图、字幕字体等问题。
6. **渲染和合成。** 确认场景后运行相同命令但去掉 `--stills auto`；有叠化时再加 `--handles` 渲染额外帧。一次只运行一个 GPU 渲染任务。随后运行 `python kit/finish.py story`；默认生成 `story/final.mp4`。实际命令使用环境中 Python 的路径。更改场景后换帧目录或清理该项目内对应旧帧，避免恢复渲染时复用旧画面。
7. **验证和交付。** 运行 `python kit/check.py story`，阅读报告并查看抽帧；听中文发音、核对同步与字幕。机械 PASS 不等于质量合格。独立评审可由任何模型、人工或当前 Agent 单独复查完成，不要求新 Claude 会话。中文按 [中文评分补充](references/chinese.md) 覆盖旧评分表中的英语指标。交付视频、工程和实际检查结果，注明估算时间轴或未完成检查，不能将下载成功或脚本可编译描述成成片通过。

## 输出与边界

- 主要产物在工作副本 `story/`：`script.json`、`sources.md`、角色配置、`scene.py`、`voice.wav`、`timing.json`、`captions.json`、`final.mp4`、`check/report.md`。
- 默认使用本地免费工具，不依赖订阅、API key 或登录；宿主 Agent 自身费用不属于此承诺。已有用户授权的语音服务可以通过音频导入接入。
- 原作者测试记录保存在 `references/upstream-PROOF.md`，不是此适配版的验证证明；测试覆盖见 [验证记录](references/validation.md)。
- 保留根目录 MIT 许可证；外部语音模型、字体、素材遵循各自许可证，来源见原包资源记录。技能不会授予宿主本来没有的执行权限或渲染能力。
