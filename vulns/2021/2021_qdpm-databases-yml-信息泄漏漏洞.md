---
title: qdPM databases.yml 信息泄漏漏洞
cve: ''
severity: 中危
type: 信息泄漏
vendor: qdpm
product: qdPM
published: '2021-08-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nTOcGXc2h_rwrQtFRu5f_K6DWRxbzLXesn0wea3v6XX6-dDwulO8ypc0NnAjVndMswfGBsJsQo8CGFGn
references:
- https://www.ddpoc.com/DVB-2021-2669.html
---

# qdPM databases.yml 信息泄漏漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nTOcGXc2h_rwrQtFRu5f_K6DWRxbzLXesn0wea3v6XX6-dDwulO8ypc0NnAjVndMswfGBsJsQo8CGFGn) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄漏
- **影响产品**：qdPM
- **收录日期**：2021-08-06
- **PoC 状态**：Not yet public

## 描述

qdPM 是一个免费的基于 Web 的项目管理工具，适用于处理多个项目的小型团队。它是完全可配置的 。qdPM/core/config/databases.yml存在信息泄漏漏洞,攻击者可利用该漏洞获取系统敏感信息等.

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2669.html
