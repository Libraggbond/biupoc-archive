---
title: 用友GRP-U8系统SQL注入导致命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: 用友
product: 用友GRP-U8
published: '2021-07-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qaH3Bkx0IWFzpgOiCzDir5FXXNJKMvpH3oPnk2MDp6wyXW3vpHySu5Eb-dZsCzzP7rC5Vi_keJ7_FSxI_4RMXcIYRTR_e6j8dPLO4vw8
references:
- https://www.ddpoc.com/DVB-2021-2589.html
---

# 用友GRP-U8系统SQL注入导致命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qaH3Bkx0IWFzpgOiCzDir5FXXNJKMvpH3oPnk2MDp6wyXW3vpHySu5Eb-dZsCzzP7rC5Vi_keJ7_FSxI_4RMXcIYRTR_e6j8dPLO4vw8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：用友GRP-U8
- **收录日期**：2021-07-16
- **PoC 状态**：Not yet public

## 描述

用友GRP-U8R10行政事业财务管理软件是用友公司专注于国家电子政务事业，基于云计算技术所推出的新一代产品，是我国行政事业财务领域最专业的政府财务管理软件。该系统被曝存在命令执行漏洞，当用户可以控制命令执行函数中的参数时，将可注入恶意系统命令到正常命令中，造成命令执行攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2589.html
