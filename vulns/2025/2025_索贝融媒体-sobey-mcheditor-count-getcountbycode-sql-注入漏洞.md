---
title: 索贝融媒体 /sobey-mchEditor/count/getCountByCode SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,盲注
vendor: 索贝
product: 索贝融媒体
published: '2025-11-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wloxfhfmpLV4sadYYmYDTXlgDrBDLLujSIYj5yN_-rKAmEhj2nL-hTP1w_a_vbq_8A6dZXPRU8p9vYMN8a0A4oRCiwgikn7G7wGKMIPjMNvLPNDcnvU1S-MUmHhwBA
references:
- https://cn-sec.com/archives/4407586.html
- https://mrxn.net/jswz/sobey-getCountByCode-sqli.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%88%90%E9%83%BD%E7%B4%A2%E8%B4%9D%E6%95%B0%E7%A0%81%E7%A7%91%E6%8A%80/%E7%B4%A2%E8%B4%9D%E8%9E%8D%E5%AA%92%E4%BD%93search%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/sobey-count-catalogArticles-sqli.html
- https://cn-sec.com/archives/tag/%E7%B4%A2%E8%B4%9D%E8%9E%8D
- https://www.ddpoc.com/DVB-2024-8478.html
- https://mrxn.net/jswz/page/12
---

# 索贝融媒体 /sobey-mchEditor/count/getCountByCode SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wloxfhfmpLV4sadYYmYDTXlgDrBDLLujSIYj5yN_-rKAmEhj2nL-hTP1w_a_vbq_8A6dZXPRU8p9vYMN8a0A4oRCiwgikn7G7wGKMIPjMNvLPNDcnvU1S-MUmHhwBA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,盲注
- **影响产品**：索贝融媒体
- **收录日期**：2025-11-03
- **PoC 状态**：Not yet public

## 描述

索贝融媒体是一款面向媒体行业的综合内容管理平台。该平台的/sobey-mchEditor/count/getCountByCode接口存在SQL注入漏洞，由于未对用户输入的userCode、status和createDate参数进行充分过滤，攻击者可构造恶意SQL语句获取数据库敏感信息。此漏洞可能导致数据库被完全控制，威胁业务数据安全。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/4407586.html
- https://mrxn.net/jswz/sobey-getCountByCode-sqli.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%88%90%E9%83%BD%E7%B4%A2%E8%B4%9D%E6%95%B0%E7%A0%81%E7%A7%91%E6%8A%80/%E7%B4%A2%E8%B4%9D%E8%9E%8D%E5%AA%92%E4%BD%93search%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/sobey-count-catalogArticles-sqli.html
- https://cn-sec.com/archives/tag/%E7%B4%A2%E8%B4%9D%E8%9E%8D
- https://www.ddpoc.com/DVB-2024-8478.html
- https://mrxn.net/jswz/page/12
