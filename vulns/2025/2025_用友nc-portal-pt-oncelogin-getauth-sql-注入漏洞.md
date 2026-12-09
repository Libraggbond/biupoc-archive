---
title: 用友NC /portal/pt/oncelogin/getAuth SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 用友
product: 用友NC
published: '2025-08-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wKs9uE5t53LmWwcfj4EBNZmxNuoiidk-QO9Gx4IiesARMaTCYlZ1qP9f1cMTTC32puNseoWt5RzC73hOgaG6370p3sV9L2-0PaaWXfyYGg
references:
- https://mrxn.net/jswz/yonyou-nc-oncelogin-getAuth-sqli.html
- https://ddpoc.com/DVB-2025-10397.html
---

# 用友NC /portal/pt/oncelogin/getAuth SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wKs9uE5t53LmWwcfj4EBNZmxNuoiidk-QO9Gx4IiesARMaTCYlZ1qP9f1cMTTC32puNseoWt5RzC73hOgaG6370p3sV9L2-0PaaWXfyYGg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：用友NC
- **收录日期**：2025-08-21
- **PoC 状态**：Not yet public

## 描述

该漏洞存在于用友NC的 /portal/pt/oncelogin/getAuth 接口中，可能允许攻击者通过SQL注入获取数据库中的敏感信息，甚至可能导致数据库被完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/yonyou-nc-oncelogin-getAuth-sqli.html
- https://ddpoc.com/DVB-2025-10397.html
