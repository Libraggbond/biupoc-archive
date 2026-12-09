---
title: 美特CRM /headimgsave SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,HW-2025,AI
vendor: 美特
product: 美特CRM
published: '2025-07-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/z2IxfnWdDYCncC4Kyc5GODZ_2GRelxyiZirimOPrSw67zWnpsD6Kw68W-dlFXozhDAuAgiqyxUxlAQNNWA5YIg
references:
- https://cn-sec.com/archives/4718772.html
- https://mrxn.net/tag/%E6%BC%8F%E6%B4%9E/page/15
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://mrxn.net/jswz/metasoft-mcc_login-workerid-sqli.html
- https://www.ddpoc.com/DVB-2024-7039.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.wlaqsys.com/archives/12282
- https://www.tutusec.com/author/3/page/7
- https://mrxn.net/jswz
- https://www.redpacketsecurity.com/cve-alert-cve-2026-6629-metasoft-metacrm/
---

# 美特CRM /headimgsave SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/z2IxfnWdDYCncC4Kyc5GODZ_2GRelxyiZirimOPrSw67zWnpsD6Kw68W-dlFXozhDAuAgiqyxUxlAQNNWA5YIg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,HW-2025,AI
- **影响产品**：美特CRM
- **收录日期**：2025-07-07
- **PoC 状态**：Not yet public

## 描述

美特CRM是一款企业客户关系管理系统，旨在帮助企业优化客户管理流程并提升客户满意度。美特CRM的 /headimgsave 接口存在SQL注入漏洞，攻击者可以通过构造恶意的SQL语句，未经授权地访问和操作数据库，可能导致敏感数据泄露或数据库被破坏。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/4718772.html
- https://mrxn.net/tag/%E6%BC%8F%E6%B4%9E/page/15
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://mrxn.net/jswz/metasoft-mcc_login-workerid-sqli.html
- https://www.ddpoc.com/DVB-2024-7039.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.wlaqsys.com/archives/12282
- https://www.tutusec.com/author/3/page/7
- https://mrxn.net/jswz
- https://www.redpacketsecurity.com/cve-alert-cve-2026-6629-metasoft-metacrm/
