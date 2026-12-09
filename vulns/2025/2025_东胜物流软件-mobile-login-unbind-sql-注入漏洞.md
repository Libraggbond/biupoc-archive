---
title: 东胜物流软件 /Mobile/Login/UnBind SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 东胜
product: 东胜物流软件
published: '2025-11-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yAN6ykUbCJSpdlWsTkpXbvZkCDgHJfs9MmzxNkoYtb7HRxc-u2XaVfJW7KPV5YOqoJDugSfqsRMslux--HIaEfGRAVviPPB_Xzxx4wf1xinMnC8
references:
- https://cn-sec.com/archives/4661973.html
- https://cn-sec.com/archives/4694159.html
- https://www.ddpoc.com/DVB-2025-10312.html
- https://cn-sec.com/archives/4678862.html
- https://cn-sec.com/archives/tag/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81
- https://www.wlaqsys.com/archives/12189
---

# 东胜物流软件 /Mobile/Login/UnBind SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yAN6ykUbCJSpdlWsTkpXbvZkCDgHJfs9MmzxNkoYtb7HRxc-u2XaVfJW7KPV5YOqoJDugSfqsRMslux--HIaEfGRAVviPPB_Xzxx4wf1xinMnC8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：东胜物流软件
- **收录日期**：2025-11-14
- **PoC 状态**：Not yet public

## 描述

东胜物流软件存在SQL注入漏洞，攻击者可以通过向/Mobile/Login/UnBind接口发送特制的SQL语句，利用该漏洞获取数据库中的敏感信息，可能导致数据泄露、篡改或系统控制等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/4661973.html
- https://cn-sec.com/archives/4694159.html
- https://www.ddpoc.com/DVB-2025-10312.html
- https://cn-sec.com/archives/4678862.html
- https://cn-sec.com/archives/tag/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81
- https://www.wlaqsys.com/archives/12189
