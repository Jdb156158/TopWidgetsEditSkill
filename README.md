# TopWidgetsEditSkill
TopWidgetsEditSkill做小组件一流，准确，快速。

这是一个面向 TOP WIDGETS⁺ 网页编辑器的 Codex 技能，涵盖按参考图搭建组件、配置动态数据和快捷动作，以及保存草稿后的逐张复查。

## 使用方法

1. 下载本仓库，把整个 `top-widgets-editor/` 文件夹复制到本机 Codex 的技能目录，例如 `~/.codex/skills/`。
2. 在 [TOP WIDGETS⁺ 编辑器](https://x.xiaozujian.com/?projectType=1) 登录。使用 Codex 支持的浏览器操作方式打开目标项目。
3. 在 Codex 发出下面这条指令。

   > 使用 `$top-widgets-editor` 按参考图制作小号天气组件，绑定实时温度和风速，保存草稿后给我看网页实拍。

## 开工前自动更新

每台电脑首次升级时，请把完整的 `top-widgets-editor/` 文件夹（含 `scripts/`）安装到技能目录。先保留尚未同步的本地修改。旧版缺少检查入口，需要手动升级这一次。

之后 Codex 按技能指令在每批组件任务开始前调用 Python 3 和 Git，检查本仓库的 `main` 分支。如有新版且本机与已发布版本一致，就先更新并重读技能。遇到断网或本地改动时，保留本机版本并提示。检查只在任务开始时运行，不在后台常驻，也不会上传草稿或素材。

## 技能文件

- [技能正文](top-widgets-editor/SKILL.md)
- [编辑器操作](top-widgets-editor/references/editor-operations.md)
- [复查与交付](top-widgets-editor/references/verification.md)
