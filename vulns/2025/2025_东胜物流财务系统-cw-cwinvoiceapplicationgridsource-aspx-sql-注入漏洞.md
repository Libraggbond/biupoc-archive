---
title: 东胜物流财务系统 /CW/CwInvoiceApplicationGridSource.aspx SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 东胜
product: 东胜物流财务系统
published: '2025-11-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bzfgh6YFjTHhQgnun_IMzBD6W2Gsxctdax1bFQbEuXLUtRY_DBkOS2-OxyQq1jvFzYUT9vFRJe-ye3s5cBUnZWdw1SRVCCYrE7M4ViQoJWIHtEPI33oMPM8nxczki_4-8y9YadJyKpO75abc
references:
- https://www.gm7.org/archives/16936
- https://github.com/hackoadmin/POC2/blob/main/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6GetDataListCA%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://starmap.dbappsecurity.com.cn/info/7130
- https://itec.tsyzh.edu.cn/info/1005/1100.htm
- https://avd.aliyun.com/detail?id=AVD-2024-1757911
- https://www.secevery.com/toBugInfo?id=1856621757140353025
- https://www.ddpoc.com/DVB-2024-8080.html
---

# 东胜物流财务系统 /CW/CwInvoiceApplicationGridSource.aspx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bzfgh6YFjTHhQgnun_IMzBD6W2Gsxctdax1bFQbEuXLUtRY_DBkOS2-OxyQq1jvFzYUT9vFRJe-ye3s5cBUnZWdw1SRVCCYrE7M4ViQoJWIHtEPI33oMPM8nxczki_4-8y9YadJyKpO75abc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：东胜物流财务系统
- **收录日期**：2025-11-07
- **PoC 状态**：Not yet public

## 描述

东胜物流财务系统存在SQL注入漏洞，攻击者可以通过向/CW/CwInvoiceApplicationGridSource.aspx接口发送特制的SQL语句，触发数据库错误响应，进而可能获取敏感数据或执行恶意操作。该漏洞可能导致数据库被完全控制，数据泄露或篡改。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.gm7.org/archives/16936
- https://github.com/hackoadmin/POC2/blob/main/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6GetDataListCA%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://starmap.dbappsecurity.com.cn/info/7130
- https://itec.tsyzh.edu.cn/info/1005/1100.htm
- https://avd.aliyun.com/detail?id=AVD-2024-1757911
- https://www.secevery.com/toBugInfo?id=1856621757140353025
- https://www.ddpoc.com/DVB-2024-8080.html
