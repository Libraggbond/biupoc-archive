---
title: 亿赛通电子文档安全管理系统 /CDGServer3/3g/WorkFlowAction;Servicelogin SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,盲注
vendor: ''
product: 亿赛通电子文档安全管理系统
published: '2025-11-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VHSzow_sUDrKn8JZGG-K402A8gaVFX8qqymoSjXjVcbW2Eg_6xcuktvjjhaqFj185TamoatmuR5xOo5VH37FCu9KiXw_pQJAlEKxN6y3fV5EJ1aDtYCvp5sIHaJDuR5Dw6Shm3vLT-aMtbCykuIhExRxxp3bYh_GreUSpl4H
references:
- https://mrxn.net/jswz/esafenet-WorkFlowAction-sqli-2.html
- https://stack.chaitin.com/vuldb/detail/f7534420-9ab1-41a0-9dc0-b910e0fb1bf0
- https://github.com/kk12-30/2025hvv
- https://cn-sec.com/archives/4444068.html
- https://wiki.shikangsi.com/post/5931/
---

# 亿赛通电子文档安全管理系统 /CDGServer3/3g/WorkFlowAction;Servicelogin SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VHSzow_sUDrKn8JZGG-K402A8gaVFX8qqymoSjXjVcbW2Eg_6xcuktvjjhaqFj185TamoatmuR5xOo5VH37FCu9KiXw_pQJAlEKxN6y3fV5EJ1aDtYCvp5sIHaJDuR5Dw6Shm3vLT-aMtbCykuIhExRxxp3bYh_GreUSpl4H) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,盲注
- **影响产品**：亿赛通电子文档安全管理系统
- **收录日期**：2025-11-03
- **PoC 状态**：Not yet public

## 描述

亿赛通电子文档安全管理系统是一款专为机关、金融及企事业单位设计的电子文档安全管理软件，提供全生命周期的数据保护。其 WorkFlowAction 接口存在 SQL 注入漏洞，攻击者可以通过构造特定的 POST 请求，在 flowId 参数中注入恶意 SQL 代码，利用该漏洞对数据库执行任意 SQL 操作。攻击者可以通过注入 WAITFOR DELAY 命令，导致数据库响应时间延迟，从而确认 SQL 注入的成功。此漏洞可能导致数据库中的敏感信息泄露、篡改或删除，严重威胁系统的安全性和数据完整性。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/esafenet-WorkFlowAction-sqli-2.html
- https://stack.chaitin.com/vuldb/detail/f7534420-9ab1-41a0-9dc0-b910e0fb1bf0
- https://github.com/kk12-30/2025hvv
- https://cn-sec.com/archives/4444068.html
- https://wiki.shikangsi.com/post/5931/
