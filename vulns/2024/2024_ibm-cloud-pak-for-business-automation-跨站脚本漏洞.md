---
title: IBM Cloud Pak for Business Automation 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: ''
product: IBM Cloud Pak for Business Automation
published: '2024-07-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Eu8nrFAAGJV0cwAM8imcNA4gb67T1IPeQJYesRLuhQIujnIEFM1wdbNRq-cOQemxi8fKki_y1q7fepMa8DxmloIH2NMozERs4F3Wf3ewVjVG2-Q
references: []
---

# IBM Cloud Pak for Business Automation 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Eu8nrFAAGJV0cwAM8imcNA4gb67T1IPeQJYesRLuhQIujnIEFM1wdbNRq-cOQemxi8fKki_y1q7fepMa8DxmloIH2NMozERs4F3Wf3ewVjVG2-Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：IBM Cloud Pak for Business Automation
- **收录日期**：2024-07-11
- **PoC 状态**：Not yet public

## 描述

IBM Cloud Pak for Business Automation是美国国际商业机器（IBM）公司的一组模块化的集成软件组件，专为任何混合云而构建，旨在实现工作自动化和加速业务增长。 IBM Cloud Pak for Business Automation存在跨站脚本漏洞，该漏洞源于允许特权用户在Web UI中嵌入任意JavaScript代码，导致受信任会话中的凭据泄露。以下版本受到影响：18.0.0、18.0.1、18.0.2、19.0.1、19.0.2、19.0.3、20.0.1、20.0.2、20.0.3、21.0.1、21.0.2、21.0.3、22.0.1、22.0.2、23.0.1 和 23.0.2。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
