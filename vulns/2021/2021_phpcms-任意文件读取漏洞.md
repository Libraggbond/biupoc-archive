---
title: phpcms-任意文件读取漏洞
cve: ''
severity: 高危
type: 任意文件读取
vendor: php
product: PHP
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-RNc6AvoFs4kAOYzINyaqqdqhoJR-wPrIqAlFgkIoIMQ1DInTqREuwoHh7xywUyxvGe9vi-tw2t24g
references:
- https://www.ddpoc.com/DVB-2021-1917.html
---

# phpcms-任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-RNc6AvoFs4kAOYzINyaqqdqhoJR-wPrIqAlFgkIoIMQ1DInTqREuwoHh7xywUyxvGe9vi-tw2t24g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件读取
- **影响产品**：PHP
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】phpcms 【涉及版本】v9 - v9.15 【漏洞描述】phpcms中，攻击者通过构造特殊URL地址，触发系统web应用程序报错，在回显内容中，获取网站敏感信息；

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1917.html
