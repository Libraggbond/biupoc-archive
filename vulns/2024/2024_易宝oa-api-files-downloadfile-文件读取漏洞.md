---
title: 易宝OA /api/files/DownloadFile 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 易宝
product: 易宝OA
published: '2024-06-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4NznJXRgNcHWG8R8sztHED5N6KkIyyKmxlPXsKpYJKPKb8Wm9gjWs4M5c6n4xFir6wHs-iqBlm210leQNoLfJOMkxdhNBx8D0PWXiQ
references:
- https://gobysec.net/updates#Yibao-OA
---

# 易宝OA /api/files/DownloadFile 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4NznJXRgNcHWG8R8sztHED5N6KkIyyKmxlPXsKpYJKPKb8Wm9gjWs4M5c6n4xFir6wHs-iqBlm210leQNoLfJOMkxdhNBx8D0PWXiQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：易宝OA
- **收录日期**：2024-06-21
- **PoC 状态**：Not yet public

## 描述

易宝OA是一款非常强大的手机办公软件，这里不仅为广大的用户提供了一个更好的工作日历，而且每个人都可以在这里进行重要事项的记录，同时软件中还拥有更好的打卡系统，让用户可以快速记录自己的工作时常，而且调班与补卡也会更加的简单，让你工作活跃度得到提升。易宝OA&nbsp;/api/files/DownloadFile 路径下存在文件读取漏洞，攻击者可通过该漏洞读取系统重要文件（如数据库配置文件、系统配置文件）、数据库配置文件等等，导致网站处于极度不安全状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Yibao-OA
