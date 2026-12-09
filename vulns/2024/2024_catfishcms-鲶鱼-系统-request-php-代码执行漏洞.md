---
title: CatfishCMS（鲶鱼）系统 Request.php 代码执行漏洞
cve: ''
severity: 严重
type: 代码执行
vendor: ''
product: Catfish CMS
published: '2024-07-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/r4C9sCyJC_WhOqOgvwQtXRLqvtKIMOiWjObM64SdNU9605SQww3sl3cvROdfiz56NGezbs_5AZKn4shE_Yc5DmCpz4Wiyi0K_MJpLlz7tkryCiC8XHM
references:
- https://gobysec.net/updates#CatfishCMS
---

# CatfishCMS（鲶鱼）系统 Request.php 代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/r4C9sCyJC_WhOqOgvwQtXRLqvtKIMOiWjObM64SdNU9605SQww3sl3cvROdfiz56NGezbs_5AZKn4shE_Yc5DmCpz4Wiyi0K_MJpLlz7tkryCiC8XHM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行
- **影响产品**：Catfish CMS
- **收录日期**：2024-07-10
- **PoC 状态**：Not yet public

## 描述

CatfishCMS（鲶鱼）系统是一款开源的内容管理平台。CatfishCMS（鲶鱼）系统 Request.php 存在代码执行漏洞。攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个web服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#CatfishCMS
