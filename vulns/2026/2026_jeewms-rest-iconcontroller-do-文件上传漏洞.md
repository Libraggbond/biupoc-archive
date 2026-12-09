---
title: JeeWMS /rest/../iconController.do 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: jeewms
product: JeeWMS
published: '2026-05-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/oDqjaJBHSqOJVnB7wYi9oZ1ryvCc1ZvitPNJb_TneRVjAS6fN6NWhYsA2YPCMhXBANgyBE91NHi3tplzizjvcbM5sI-fcZAxZmwNOb5UWw
references:
- https://mrxn.net/jswz/JeeWMS-iconController-upload-rce.html
- https://www.secevery.com/toBugInfo?id=1907387386675642369
- https://ddpoc.com/DVB-2025-8881.html
- https://cn-sec.com/archives/5069688.html
- https://cn-sec.com/archives/3960532.html
- https://github.com/Mr-xn/Penetration_Testing_POC
---

# JeeWMS /rest/../iconController.do 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oDqjaJBHSqOJVnB7wYi9oZ1ryvCc1ZvitPNJb_TneRVjAS6fN6NWhYsA2YPCMhXBANgyBE91NHi3tplzizjvcbM5sI-fcZAxZmwNOb5UWw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：JeeWMS
- **收录日期**：2026-05-22
- **PoC 状态**：Not yet public

## 描述

JeeWMS 是一款基于 Java 开发的开源仓储管理系统（WMS），广泛应用于制造业、电商、物流等行业，提供入库、出库、库存盘点、货位管理等核心仓储业务功能，支持多仓库、多货主的复杂业务场景。该系统 /rest/../iconController.do 接口存在文件上传漏洞，攻击者可上传任意文件至服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/JeeWMS-iconController-upload-rce.html
- https://www.secevery.com/toBugInfo?id=1907387386675642369
- https://ddpoc.com/DVB-2025-8881.html
- https://cn-sec.com/archives/5069688.html
- https://cn-sec.com/archives/3960532.html
- https://github.com/Mr-xn/Penetration_Testing_POC
