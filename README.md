# Stickman Advanced：通用中英双语 Agent Skill

制作火柴人故事竖屏动画，包含 Blender 场景工具、129 张美术素材、中文或英文旁白、动态字幕和质量检查流程。

## 使用

支持 Agent Skills 格式的宿主加载根目录 `SKILL.md`。完整执行需要文件读写、命令运行、Python 3.10+、Blender 4.2+ 和 FFmpeg；中文需要覆盖台词用字的 CJK 字体。首次安装会下载模型和依赖。

- 通用技能安装包：`dist/stickman-advanced-universal.zip`
- WorkBuddy 元数据适配包：`dist/stickman-advanced-workbuddy.zip`
- 接入说明：[references/integration.md](references/integration.md)
- 中文配置：[references/chinese.md](references/chinese.md)
- 实测范围与限制：[references/validation.md](references/validation.md)

在 WorkBuddy 的技能板块通过本地上传入口导入安装包，具体入口及权限以当前版本为准。此适配不依赖特定 Agent 的 API，但不保证所有宿主都具备视频渲染环境。

## 验证状态

已验证标准 Skill 格式、中文路径、外部逐句音频、中文字体与字幕、H.264 编码。尚未实测中文 TTS 模型发音、Blender 完整渲染及 WorkBuddy 内导入。

## 许可

保留原包 MIT 许可证。语音模型、字体和外部资源分别遵循各自许可证，详见包内来源说明。
