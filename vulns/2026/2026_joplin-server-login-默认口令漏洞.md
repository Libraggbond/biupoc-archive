---
title: Joplin Server /login 默认口令漏洞
cve: ''
severity: 严重
type: 默认口令
vendor: ''
product: Joplin Server
published: '2026-02-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/z9XOiAYn4OQe1C0YNysx_8fIGKsoxarVaCYQI0PNB_j9b-7_cptesAkjIOy8P9guRqDsQZDIWb5sSroDf8og
references:
- https://pentest-tools.com/vulnerabilities-exploits/joplin-default-login_27280
- https://mindlesstux.com/2023/09/19/Joplin/
- https://shanks.dev/posts/blog-posts/0x8/
- https://docs.techdox.nz/joplin/
- https://github.com/laurent22/joplin/blob/dev/packages/server/README.md
- https://www.linode.com/docs/marketplace-docs/guides/joplin/
- https://github.com/laurent22/joplin/security/advisories/GHSA-xj67-649m-3p8x
---

# Joplin Server /login 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/z9XOiAYn4OQe1C0YNysx_8fIGKsoxarVaCYQI0PNB_j9b-7_cptesAkjIOy8P9guRqDsQZDIWb5sSroDf8og) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：默认口令
- **影响产品**：Joplin Server
- **收录日期**：2026-02-28
- **PoC 状态**：Not yet public

## 描述

Joplin Server是一款可部署于自有基础设施的同步服务器，确保企业数据在私有安全的环境中运行。团队可协同管理笔记本并共享信息，也能将笔记发布至互联网或企业内部网络。所有操作均通过Joplin端到端加密技术全程护航。Joplin Server存在默认管理账户&nbsp;admin@localhost/admin。攻击者可通过默认口令漏洞控制整个平台，使用管理员权限操作核心的功能。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://pentest-tools.com/vulnerabilities-exploits/joplin-default-login_27280
- https://mindlesstux.com/2023/09/19/Joplin/
- https://shanks.dev/posts/blog-posts/0x8/
- https://docs.techdox.nz/joplin/
- https://github.com/laurent22/joplin/blob/dev/packages/server/README.md
- https://www.linode.com/docs/marketplace-docs/guides/joplin/
- https://github.com/laurent22/joplin/security/advisories/GHSA-xj67-649m-3p8x
