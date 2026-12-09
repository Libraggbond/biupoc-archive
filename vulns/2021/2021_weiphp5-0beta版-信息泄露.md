---
title: WeiPHP5.0beta版-信息泄露
cve: ''
severity: 高危
type: 信息泄漏
vendor: php
product: PHP
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/i6OrdiT7H2R8xJpVTlX14bM0uS12GscEE3qy2HbChmVyTb8FnqonWaaNCT04Yt-teNQ2Cnt5
references:
- https://www.ddpoc.com/DVB-2021-721.html
---

# WeiPHP5.0beta版-信息泄露

> 数据来源：[BiuPoC](https://poc.biu.life/ti/i6OrdiT7H2R8xJpVTlX14bM0uS12GscEE3qy2HbChmVyTb8FnqonWaaNCT04Yt-teNQ2Cnt5) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄漏
- **影响产品**：PHP
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】VOS3000虚拟运营支撑系统 【涉及版本】WeiPHP V2.0 【漏洞描述】WeiPHP5.0beta版存在信息泄露，日志文件可直接访问，可以直接看到用户的账号密码信息和服务器其他敏感信息，还可利用日志文件中泄露的cookie直接登陆后台。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-721.html
