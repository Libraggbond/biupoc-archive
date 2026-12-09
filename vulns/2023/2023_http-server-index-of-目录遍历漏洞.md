---
title: Http Server Index of 目录遍历漏洞
cve: ''
severity: 高危
type: 目录遍历
vendor: ''
product: Http Server
published: '2023-12-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FgQx_vxgTvl1X-umhq7pgO-lWI03qRLDwI39Jb_S_Qtaa5mDeIdeXkp422C-m40hOOlpYtgGA_lO9NekkCiZSA
references:
- https://gobysec.net/updates#Http
---

# Http Server Index of 目录遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FgQx_vxgTvl1X-umhq7pgO-lWI03qRLDwI39Jb_S_Qtaa5mDeIdeXkp422C-m40hOOlpYtgGA_lO9NekkCiZSA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：目录遍历
- **影响产品**：Http Server
- **收录日期**：2023-12-22
- **PoC 状态**：Not yet public

## 描述

当网站开启目录浏览功能时，它允许浏览者直接浏览和查看网站的目录结构以及目录中的文件内容。这样的功能可以提供一种方便的方式来探索和访问网站上的文件。由于服务器配置不当引起的安全漏洞如果服务器没有设置默认索引文件或手动启用了目录浏览功能，攻击者就能够通过该漏洞获得服务器上目录的完整列表，并有可能访问到敏感文件，如备份文件、数据库文件、源代码等。这种情况下，攻击者可以利用目录浏览漏洞泄露大量敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Http
