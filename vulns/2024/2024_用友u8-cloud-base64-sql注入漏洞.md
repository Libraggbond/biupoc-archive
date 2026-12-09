---
title: 用友U8 Cloud base64 SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友U8 Cloud
published: '2024-03-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/H0_D1DYlRWg-ZI9I5MhiCeCcbmMHpRIw-MKQ3w5LqtPFQ2fETTBD9kqoVe3sk0kgdLFUNKCl3Bz3K2HcQBo
references:
- https://www.ddpoc.com/DVB-2024-6415.html
---

# 用友U8 Cloud base64 SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/H0_D1DYlRWg-ZI9I5MhiCeCcbmMHpRIw-MKQ3w5LqtPFQ2fETTBD9kqoVe3sk0kgdLFUNKCl3Bz3K2HcQBo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友U8 Cloud
- **收录日期**：2024-03-13
- **PoC 状态**：Not yet public

## 描述

用友U8 Cloud base64 接口处存在SQL注入漏洞，未授权的攻击者可通过此漏洞获取数据库权限，从而盗取用户数据，造成用户信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6415.html
