---
title: pyLoad Flask Config信息泄露
cve: ''
severity: 中危
type: 信息泄漏
vendor: pyload
product: Pyload
published: '2024-02-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BJczn-Vvphh0zJ6RRrRJ0FjfaYPFT8sWZD8Xgt1zVqsAvlZmVzlDfdl9x9_VsjeXBKYLgIcq6VU
references:
- https://www.ddpoc.com/DVB-2024-6161.html
---

# pyLoad Flask Config信息泄露

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BJczn-Vvphh0zJ6RRrRJ0FjfaYPFT8sWZD8Xgt1zVqsAvlZmVzlDfdl9x9_VsjeXBKYLgIcq6VU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄漏
- **影响产品**：Pyload
- **收录日期**：2024-02-19
- **PoC 状态**：Not yet public

## 描述

任何未经身份验证的用户都可以浏览到特定的URL以公开Flask配置，包括“SECRET_KEY”变量。此问题已在0.5.0b3.dev77版本中进行了修补。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6161.html
