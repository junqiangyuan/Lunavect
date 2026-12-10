# Issue tracker: GitHub

本项目的问题和规格记录在 GitHub Issues：
https://github.com/junqiangyuan/Lunavect/issues

使用 `gh` CLI 操作，并确保目标始终是 junqiangyuan/Lunavect。

## 常用操作

- 创建问题：`gh issue create --repo junqiangyuan/Lunavect`
- 查看问题：`gh issue view <编号> --repo junqiangyuan/Lunavect`
- 列出问题：`gh issue list --repo junqiangyuan/Lunavect`
- 添加或移除标签：`gh issue edit <编号> --repo junqiangyuan/Lunavect --add-label <标签>`，
  或使用 `--remove-label <标签>`。
- 关闭问题：先记录关闭原因，再执行
  `gh issue close <编号> --repo junqiangyuan/Lunavect`。

多行问题正文或评论使用文件并通过 `--body-file` 提交。

## 父子问题和依赖

支持时使用 GitHub 原生子问题和依赖关系。
如果不可用，在子问题正文中记录 `Part of #<编号>`，
并使用 `Blocked by: #<编号>` 记录阻塞关系。
所有阻塞问题关闭后，问题才视为解除阻塞。

## Pull request 分流

PRs as a request surface: no.

## 技能约定

- “发布到问题跟踪器”指创建 GitHub Issue。
- “获取相关工单”指读取对应的 GitHub Issue。
