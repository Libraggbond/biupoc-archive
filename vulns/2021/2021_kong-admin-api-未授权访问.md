---
title: kong-Admin API-未授权访问
cve: ''
severity: 高危
type: 认证绕过/未认证
vendor: ''
product: Kong
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/tYZRct-QzmadALB9h_qrpaOur1Ur-M17yoSUQuH0955JLzlBNE3kjY6yu_TUxjmR2RYwuliXSQ
references:
- https://www.ddpoc.com/DVB-2021-1229.html
---

# kong-Admin API-未授权访问

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tYZRct-QzmadALB9h_qrpaOur1Ur-M17yoSUQuH0955JLzlBNE3kjY6yu_TUxjmR2RYwuliXSQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：Kong
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Kong 【漏洞描述】 Kong附带了一个用于管理目的的内部 RESTful Admin API。可以将对AdminAPI的请求发送到群集中的任何节点，并且Kong将使所有节点上的配置保持一致。8001 是AdminAPI侦听的默认端口。此API专为内部使用而设置，可完全控制Kong，因此在设置Kong环境时应小心谨慎，以避免公开曝光此API。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1229.html
