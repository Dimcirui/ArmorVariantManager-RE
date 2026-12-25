# Armor Variant Manager · Resident Evil & Onimusha

| 游戏 | 下载 |
| --- | --- |
| 怪物猎人：荒野 / 崛起 | [怪猎版 · Monster Hunter](https://github.com/Monkeysama/ArmorVariantManager/releases/latest) |
| 生化危机 4 重制版 / 生化危机 9：安魂曲 / 鬼武者：剑之道 | [RE 版 · Resident Evil & Onimusha](https://github.com/Dimcirui/ArmorVariantManager-RE/releases/latest) |

《生化危机 4 重制版》《生化危机 9：安魂曲》和《鬼武者：剑之道》共用同一个 RE 版安装包。差分管理器会自动识别当前游戏。

## 安装与使用

1. 安装对应游戏的 [REFramework](https://github.com/praydog/REFramework/releases)。
2. 从上表下载 RE 版 Release 下的 **ArmorVariantManager-RE-vX.Y.Z.zip**。GitHub 自动生成的 Source code 压缩包仅包含发行仓库文件。
3. 退出游戏，把安装包解压到游戏根目录。更新前建议备份 `reframework/data` 下的个人配置。
4. 在 REFramework 的 **Script Generated UI** 中展开差分管理器。RE9 和《鬼武者：剑之道》也可以按 **F8** 打开独立面板。如需网页面板，请另装 [REFF](https://github.com/Monkeysama/REFF)。

## 鬼武者：剑之道

从 **v4.4.17** 起支持武藏。可以分别调整人形和鬼化时的材质与网格组显隐、设置调色方案，或按生命值、鬼力和战斗状态自动切换外观。

武藏的配置保存在 `reframework/data/ArmorVariantManagerOnimusha/`。更换服装模组前，建议在「整套造型」中为当前服装保存一份预设。

[RE4 使用手册（英文）](https://github.com/Monkeysama/ArmorVariantManager/blob/resident-evil/docs/RE4_USER_MANUAL_EN.md) · [使用说明与源代码](https://github.com/Monkeysama/ArmorVariantManager/tree/resident-evil) · [反馈问题](https://github.com/Dimcirui/ArmorVariantManager-RE/issues)

## 版本与来源

RE 版独立编号。每个 Release 列出上游源码标签、提交和安装包 SHA-256。插件由 [Monkeysama/ArmorVariantManager](https://github.com/Monkeysama/ArmorVariantManager) 的 `resident-evil` 分支构建，保留原项目的 [MIT 许可证](LICENSE) 和第三方声明。

[维护者发布流程](RELEASING.md)
