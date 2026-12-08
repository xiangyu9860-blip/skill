# 通用接入与环境

## 平台接入

通用包仅使用 Agent Skills 标准字段，不声明某家工具白名单。支持标准的宿主加载根目录 SKILL.md；不支持自动发现的宿主，可显式读取它并按相对路径取用资源。文本可读不等于能执行 Blender：必须具备本地或远程执行能力。

WorkBuddy：在技能板块通过“添加技能→上传技能”导入本地压缩包；入口因版本及组织权限可能不同。推荐先用通用包本地导入。开放平台发布另有 display_name、description_zh/en、version、author 等额外字段；随附的 workbuddy 版只增加这些元数据，正文和代码相同。author 是本地适配标识，正式发布前改为真实发布方。没有代用户安装或上架市场。

若平台要求 SKILL.md 位于 ZIP 顶层，将解压后的 stickman-advanced 文件夹内容重新压缩；若要求单一技能目录，使用本包默认结构。不要只上传 SKILL.md 丢弃脚本、美术和模板。受大小限制时使用本地文件夹导入，不应删除引用资源凑大小。

Codex 等宿主：将整个 stickman-advanced 目录放在该宿主文档规定的技能目录。例如 Codex 的项目级 `.agents/skills/` 或用户级 `~/.agents/skills/`。其他 Agent 的技能路径各异，不在包内硬编码。

建议首次调用：

> 使用 stickman-advanced 技能，制作一个约60秒、普通话旁白、简体中文字幕的火柴人故事短片。先检查运行环境和素材适用性，再试做开场静帧；优先使用本地工具。

## 运行位置与命令

先复制 scripts/studio 到可写工作区，例如 `<workspace>/my-video`，进入该目录。技能包所有代码及内置素材的相对位置保持不变。项目路径含中文和空格也必须作为一个命令参数传递。安装目录应保持只读。

Python 3.10+（推荐3.12）；Blender 4.2+。旧包优先尝试下载 Blender 5.2，无法下载时自行安装一个当前可用且兼容的版本，通过环境变量 BLENDER 指定后重跑 setup。Windows/Linux 自动下载分支是 x64，ARM 或 macOS 请先安装原生 Blender，不依赖 x64 自动下载。原作者在4.x下会跳过某些视觉效果。

```text
python kit/setup.py --language zh-CN
python kit/assets.py fetch
python kit/assets.py kenney
```

后两条是可选外部素材下载，内置129张画包不需要下载。执行代码前看清下载规模和缓存位置。setup 默认缓存 `~/.cache/stickman-studio`，并在工作副本的 `kit/env.json` 写入绝对路径。若宿主不允许写该缓存，应由 Agent 修改工作副本 setup.py 的 HOME 为允许的缓存路径，或在用户已配置的环境手动写 env.json；不要试图绕过权限限制。

中文 setup 添加 kokoro-onnx>=0.6.0、misaki-fork[zh]、fonttools，下载中文 Kokoro 模型/声线/词表和多语种 Whisper base。模型合计约数百MB，首次运行可能继续下载中文前端资源。离线运行必须预先缓存所有这些资源。English 模式用 `--language en-US`，仍使用英语 Kokoro 和 base.en。

未找到中文字体时显式传入 `--font /absolute/path/NotoSansCJKsc-Bold.otf`。Windows 尝试微软雅黑，macOS 尝试苹方，Linux 尝试已安装 Noto CJK；字体不随包分发，需自行遵循授权。脚本的字形检查仅检测覆盖，仍需目视验收。

不使用自动安装时，手动安装 numpy pillow soundfile faster-whisper imageio-ffmpeg fonttools（内置TTS还需 kokoro-onnx>=0.6.0、misaki-fork[zh]）。env.json 至少填写 python、blender、ffmpeg、font 的绝对路径；本地TTS额外填写 kokoro_model、kokoro_voices、kokoro_config；时间轴识别填写 whisper（多语种模型路径）。外部逐句音频模式可以没有 Kokoro 字段，whisper=null 会使用并明确标记估算时间轴。

## 核实来源（2026-12-08）

- Agent Skills 规范：https://agentskills.io/specification
- WorkBuddy 本地技能：https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market
- WorkBuddy 开放平台额外元数据：https://open.workbuddy.cn/en/docs/skill
- 中文 Kokoro 官方用法：https://github.com/thewh1teagle/kokoro-onnx/blob/main/examples/chinese.py
- 模型与声线必须配套：https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.1
