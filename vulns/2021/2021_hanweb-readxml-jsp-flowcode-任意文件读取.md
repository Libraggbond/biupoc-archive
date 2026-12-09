---
title: Hanweb readxml.jsp flowcode-任意文件读取
cve: ''
severity: 低危
type: 任意文件读取
vendor: ''
product: Hanweb
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/li-CZ738JSMRcahH7wdRCkhiZGpMf_ab2t8yo84lUsv54qUWqvOHmemZgjlcEiAdxQDgO7nbsb7e5PK-KYTNlud0wr6yq7c
references:
- https://www.ddpoc.com/DVB-2021-1086.html
---

# Hanweb readxml.jsp flowcode-任意文件读取

> 数据来源：[BiuPoC](https://poc.biu.life/ti/li-CZ738JSMRcahH7wdRCkhiZGpMf_ab2t8yo84lUsv54qUWqvOHmemZgjlcEiAdxQDgO7nbsb7e5PK-KYTNlud0wr6yq7c) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：任意文件读取
- **影响产品**：Hanweb
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Hanweb 【涉及版本】opr_readfile.jsp filename 【漏洞描述】该程序存在任意文件读取漏洞,由于参数flowcode未过滤导致可读取敏感文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1086.html
