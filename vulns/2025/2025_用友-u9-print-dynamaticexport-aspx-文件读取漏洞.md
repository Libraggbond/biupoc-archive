---
title: 用友 U9 /print/DynamaticExport.aspx 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取,HW-2025
vendor: 用友
product: 用友U9
published: '2025-07-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4O566H_ScYQd9ESRZFdVzJybMD9AlwVvWu9cpkg-5Xza7Cd4RueU8w9TOegCxNXFsDfgGm8H9GHza2hfncZewS4w0l4fkOyiWXEWtP-I3CEcThw
references:
- https://www.cnblogs.com/ZyonSec/p/18984904
- https://www.cnblogs.com/0day-li/p/19007070
- https://www.ufida168.com/support/1595245675881263104-40-10.html
- https://github.com/kk12-30/2025hvv
- https://cn-sec.com/archives/4243443.html
- https://www.ufida168.com/support/1648490670068043776-20-10.html
---

# 用友 U9 /print/DynamaticExport.aspx 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4O566H_ScYQd9ESRZFdVzJybMD9AlwVvWu9cpkg-5Xza7Cd4RueU8w9TOegCxNXFsDfgGm8H9GHza2hfncZewS4w0l4fkOyiWXEWtP-I3CEcThw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取,HW-2025
- **影响产品**：用友U9
- **收录日期**：2025-07-09
- **PoC 状态**：Not yet public

## 描述

用友 U9 是一款广泛应用于企业资源计划（ERP）管理的企业管理软件。该漏洞存在于 /print/DynamaticExport.aspx 接口，攻击者可以通过构造特定的请求读取服务器上的任意文件，可能导致敏感信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/ZyonSec/p/18984904
- https://www.cnblogs.com/0day-li/p/19007070
- https://www.ufida168.com/support/1595245675881263104-40-10.html
- https://github.com/kk12-30/2025hvv
- https://cn-sec.com/archives/4243443.html
- https://www.ufida168.com/support/1648490670068043776-20-10.html
