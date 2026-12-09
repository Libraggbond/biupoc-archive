---
title: valtimo-frontend-libraries 日志信息泄露漏洞
cve: ''
severity: 严重
type: 敏感信息泄露
vendor: ''
product: valtimo frontend libraries
published: '2024-05-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/w9hlG-M5NrsMMH-1mG1TtkETHKArkbtP8Hze-nUJv2wiVj1gzseFTjzhsNKhDXt6cir9p6RBzFVEUcQruY37xvaHv4afOcU_JmzyGpAv
references: []
---

# valtimo-frontend-libraries 日志信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/w9hlG-M5NrsMMH-1mG1TtkETHKArkbtP8Hze-nUJv2wiVj1gzseFTjzhsNKhDXt6cir9p6RBzFVEUcQruY37xvaHv4afOcU_JmzyGpAv) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：敏感信息泄露
- **影响产品**：valtimo frontend libraries
- **收录日期**：2024-05-20
- **PoC 状态**：Not yet public

## 描述

valtimo-frontend-libraries是Valtimo开源的一个开源业务流程和案例管理平台。 valtimo-frontend-libraries 存在日志信息泄露漏洞，该漏洞源于向 form.io 公开访问令牌，导致攻击者可以检索个人信息，或登录用户执行对 Valtimo REST API 的请求。受影响版本如下：10.8.4之前版本；11.0.0 至 11.1.5版本；11.2.0至11.2.1版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
