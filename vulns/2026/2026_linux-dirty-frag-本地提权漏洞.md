---
title: Linux Dirty Frag 本地提权漏洞
cve: ''
severity: 高危
type: 其他
vendor: ''
product: Linux
published: '2026-05-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zCY_vvrkvfT29RuD7rZ9FzajnjqOs28tw73nkFqfVAvDf6W3ahJnI6ITswlCM37RiM_9u2TulIsb7Nqgw1A
references:
- https://github.com/V4bel/dirtyfrag
- https://www.openwall.com/lists/oss-security/2026/05/07/8
- https://nsfocusglobal.com/linux-kernel-privilege-escalation-vulnerability-dirty-frag-alert/
- https://cloudlinux.zendesk.com/hc/en-us/articles/27316929981724-Vulnerability-Dirty-Frag-Local-Privilege-Escalation
- https://securityaffairs.com/191847/hacking/dirty-frag-a-new-linux-privilege-escalation-vulnerability-is-already-in-the-wild.html
- https://support.plesk.com/hc/en-us/articles/40314546777239-Dirty-Frag-vulnerability-reported-for-Linux-kernel
- https://lwn.net/Articles/1071719/
- https://thehackernews.com/2026/05/linux-kernel-dirty-frag-lpe-exploit.html
- https://www.bleepingcomputer.com/news/security/new-linux-dirty-frag-zero-day-with-poc-exploit-gives-root-privileges/
- https://almalinux.org/blog/2026-05-07-dirty-frag/
- https://access.redhat.com/security/vulnerabilities/RHSB-2026-003
- https://dirtyfrag.io
- https://www.gm7.org/archives/98634
- https://www.gm7.org/archives/98650
- https://h5.ifeng.com/c/vivoArticle/v0024H9SXwk0pAgtx7GPO2--xRFhiR9yrkc9Bx7dzB9urFcc__?isNews=1&showComments=0
---

# Linux Dirty Frag 本地提权漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zCY_vvrkvfT29RuD7rZ9FzajnjqOs28tw73nkFqfVAvDf6W3ahJnI6ITswlCM37RiM_9u2TulIsb7Nqgw1A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：Linux
- **收录日期**：2026-05-08
- **PoC 状态**：Not yet public

## 描述

Linux Dirty Frag 本地提权漏洞是通用的 Linux 本地提权漏洞链，允许低权限用户（如 uid=1000 的普通用户）直接获取 root 权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/V4bel/dirtyfrag
- https://www.openwall.com/lists/oss-security/2026/05/07/8
- https://nsfocusglobal.com/linux-kernel-privilege-escalation-vulnerability-dirty-frag-alert/
- https://cloudlinux.zendesk.com/hc/en-us/articles/27316929981724-Vulnerability-Dirty-Frag-Local-Privilege-Escalation
- https://securityaffairs.com/191847/hacking/dirty-frag-a-new-linux-privilege-escalation-vulnerability-is-already-in-the-wild.html
- https://support.plesk.com/hc/en-us/articles/40314546777239-Dirty-Frag-vulnerability-reported-for-Linux-kernel
- https://lwn.net/Articles/1071719/
- https://thehackernews.com/2026/05/linux-kernel-dirty-frag-lpe-exploit.html
- https://www.bleepingcomputer.com/news/security/new-linux-dirty-frag-zero-day-with-poc-exploit-gives-root-privileges/
- https://almalinux.org/blog/2026-05-07-dirty-frag/
- https://access.redhat.com/security/vulnerabilities/RHSB-2026-003
- https://dirtyfrag.io
- https://www.gm7.org/archives/98634
- https://www.gm7.org/archives/98650
- https://h5.ifeng.com/c/vivoArticle/v0024H9SXwk0pAgtx7GPO2--xRFhiR9yrkc9Bx7dzB9urFcc__?isNews=1&showComments=0
