---
title: 孚盟云CRM ClientCardHandler.ashx 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 孚盟云
product: 孚盟云CRM
published: '2025-08-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jyMBASGzMDkj_EvpJvILhh0Pl29z8vM5n9-8Xu-Xrqh6SMmBi3CHo98DdF5NCFFc3u-8OFVEuzIGPmw6YcWJxU_IVtKFefe8KF-FdpZ5f_HD6qmx
references:
- https://mrxn.net/jswz/fumacrm-ClientCardHandler-sqli.html
- https://www.ddpoc.com/DVB-2025-9848.html
- https://cn-sec.com/archives/4322333.html
- https://cn-sec.com/archives/4338960.html
- https://mrxn.net/tag/sql%E6%B3%A8%E5%85%A5
- https://www.wlaqsys.com/archives/12046
---

# 孚盟云CRM ClientCardHandler.ashx 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jyMBASGzMDkj_EvpJvILhh0Pl29z8vM5n9-8Xu-Xrqh6SMmBi3CHo98DdF5NCFFc3u-8OFVEuzIGPmw6YcWJxU_IVtKFefe8KF-FdpZ5f_HD6qmx) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：孚盟云CRM
- **收录日期**：2025-08-02
- **PoC 状态**：Not yet public

## 描述

孚盟云CRM ClientCardHandler.ashx 存在SQL注入漏洞，未经身份验证的远程攻击者除了可以利用 SQL注入漏洞获取数据库中的信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/fumacrm-ClientCardHandler-sqli.html
- https://www.ddpoc.com/DVB-2025-9848.html
- https://cn-sec.com/archives/4322333.html
- https://cn-sec.com/archives/4338960.html
- https://mrxn.net/tag/sql%E6%B3%A8%E5%85%A5
- https://www.wlaqsys.com/archives/12046
