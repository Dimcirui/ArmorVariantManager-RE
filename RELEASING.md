# 生化版发布

1. 在 [resident-evil](https://github.com/Monkeysama/ArmorVariantManager/tree/resident-evil) 更新版本记录和入口默认版本。例如插件版本为 `4.4.15-re` 时，更新日志标题为 `## 4.4.15-re`。
2. 测试并推送源码提交，在该提交上创建带注释的 `re-v4.4.15` 标签，仅推送该标签到上游。不要重用旧标签。上游的 `v*` 工作流不会匹配 `re-v*`。
3. 在本仓库的 [Release RE](https://github.com/Dimcirui/ArmorVariantManager-RE/actions/workflows/release.yml) 选择 **Run workflow**，选择 `main` 并填写上游标签。默认只构建和测试，保留七天的校验产物。勾选 **publish** 后，校验成功会自动创建本仓库的 `v4.4.15` Release。也可运行以下命令。

```sh
gh workflow run release.yml -R Dimcirui/ArmorVariantManager-RE --ref main -f source_tag=re-v4.4.15 -f publish=true
```

工作流检查标签提交属于上游生化分支，固定 REFF 源码版本，用 `--game re` 构建专用页面和安装包，然后解压 ZIP 核对文件清单、版本、许可和 Lua 回归。只有发布任务拥有本仓库写权限。发布前再次核对上游标签和安装包摘要。源码标签与发行标签分别指向各自仓库的提交。
