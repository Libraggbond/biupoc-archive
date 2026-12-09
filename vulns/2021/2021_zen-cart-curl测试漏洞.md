---
title: Zen Cart-curl测试漏洞
cve: ''
severity: 低危
type: 路径泄露
vendor: ''
product: Zen Cart
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/JRvmc4Z7iTZURlDlmtbKpDIogyuFv95t9RGIA-5j4AwJYIQzhjwo3zfWaCV8PV2shTU
references:
- https://www.ddpoc.com/DVB-2021-1817.html
---

# Zen Cart-curl测试漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JRvmc4Z7iTZURlDlmtbKpDIogyuFv95t9RGIA-5j4AwJYIQzhjwo3zfWaCV8PV2shTU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：路径泄露
- **影响产品**：Zen Cart
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Zen Cart 【漏洞描述】 该系统默认文件extras/ipn_test_return.php，暴露了ZenCart的路径信息，恶意攻击者可通过泄露的敏感信息进一步攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1817.html
