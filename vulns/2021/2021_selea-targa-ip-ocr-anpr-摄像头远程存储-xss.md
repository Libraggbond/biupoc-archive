---
title: Selea Targa IP OCR-ANPR 摄像头远程存储 XSS
cve: ''
severity: 低危
type: XSS
vendor: ''
product: Selea Targa
published: '2021-09-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qMuCErLEabcZjGrfL_zk8m6gdrrx7h_aDlqc27pmEeBUmbe7Jx_YfvVyFmrihCCDvyRbI95BXvikVJjuu2cRHCK0SUAD0Z5OkzsGdA
references:
- https://www.ddpoc.com/DVB-2021-2833.html
---

# Selea Targa IP OCR-ANPR 摄像头远程存储 XSS

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qMuCErLEabcZjGrfL_zk8m6gdrrx7h_aDlqc27pmEeBUmbe7Jx_YfvVyFmrihCCDvyRbI95BXvikVJjuu2cRHCK0SUAD0Z5OkzsGdA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：XSS
- **影响产品**：Selea Targa
- **收录日期**：2021-09-24
- **PoC 状态**：Not yet public

## 描述

应用程序通过 POST 请求遭受存储的XSS。当传递给“files_list”参数的输入在返回给用户之前未正确清理时，会触发该问题。这可以被利用在受影响站点的上下文中在用户的浏览器会话中执行任意HTML 和脚本代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2833.html
