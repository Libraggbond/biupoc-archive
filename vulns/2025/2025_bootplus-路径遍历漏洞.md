---
title: bootplus 路径遍历漏洞
cve: ''
severity: 中危
type: 路径遍历
vendor: ''
product: bootplus
published: '2025-01-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ZBkqUD0hh5v7Wby9qybfSP_rKVTyySDLiRccA1f1kImC7qvU46eljh41oAk9jCe2pnijug
references:
- https://cve.imfht.com/product/bootplus
- https://cve.imfht.com/detail/CVE-2025-0703
- https://www.ddpoc.com/DVB-2025-8819.html
- https://vuldb.com/vuln/293231
- https://github.com/JoeyBling/bootplus/issues/11
---

# bootplus 路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZBkqUD0hh5v7Wby9qybfSP_rKVTyySDLiRccA1f1kImC7qvU46eljh41oAk9jCe2pnijug) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：路径遍历
- **影响产品**：bootplus
- **收录日期**：2025-01-27
- **PoC 状态**：Not yet public

## 描述

bootplus是JoeyBling个人开发者的一个权限管理框架。 bootplus存在路径遍历漏洞，该漏洞源于文件src/main/java/io/github/controller/SysFileController.java的参数name会导致路径遍历。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/product/bootplus
- https://cve.imfht.com/detail/CVE-2025-0703
- https://www.ddpoc.com/DVB-2025-8819.html
- https://vuldb.com/vuln/293231
- https://github.com/JoeyBling/bootplus/issues/11
