---
title: phpsysinfo存在JSONP劫持漏洞
cve: ''
severity: 中危
type: CSRF
vendor: php
product: PHP
published: '2023-08-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ZXeZKfx-9olY8tMPEIwPHGnfCKxXfncn6851GdZpB7hY5PJWZB5NNnqajbeu2BFOHRm6NLKS0dLagw
references:
- https://www.ddpoc.com/DVB-2023-5034.html
---

# phpsysinfo存在JSONP劫持漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZXeZKfx-9olY8tMPEIwPHGnfCKxXfncn6851GdZpB7hY5PJWZB5NNnqajbeu2BFOHRm6NLKS0dLagw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：CSRF
- **影响产品**：PHP
- **收录日期**：2023-08-30
- **PoC 状态**：Not yet public

## 描述

phpsysinfo XML.php 文件存在 JSONP 劫持漏洞。当用户访问攻击者精心制作的页面时，会获取 JSON 数据并将其发送给攻击者。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-5034.html
