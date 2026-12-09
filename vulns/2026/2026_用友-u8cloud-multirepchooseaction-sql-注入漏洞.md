---
title: 用友 U8Cloud MultiRepChooseAction SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,盲注
vendor: 用友
product: 用友U8Cloud
published: '2026-04-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PDU9tqJnpcilpPZm6QWrY3JlE9zQzMC829RpidPEZ7iTUimvxiJm9nNHtDerOfytyq1tHiIc56RzG6hbA-C_-H5xE8Nh9oW_nXihdow
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3MultiRepChooseAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-8150.html
- https://cn-sec.com/archives/3167360.html
- https://cn-sec.com/archives/3178841.html
- https://github.com/zan8in/wy876-POC
- https://www.ihonker.com/thread-32826-1-1.html
- https://github.com/novysodope/fupo_for_yonyou
---

# 用友 U8Cloud MultiRepChooseAction SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PDU9tqJnpcilpPZm6QWrY3JlE9zQzMC829RpidPEZ7iTUimvxiJm9nNHtDerOfytyq1tHiIc56RzG6hbA-C_-H5xE8Nh9oW_nXihdow) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,盲注
- **影响产品**：用友U8Cloud
- **收录日期**：2026-04-14
- **PoC 状态**：Not yet public

## 描述

用友U8Cloud是用友网络科技股份有限公司面向成长型和创新型企业推出的云ERP管理平台，涵盖财务管理、供应链管理、人力资源管理、生产制造管理、协同办公等核心业务模块，支持多组织、多地点、多币种的复杂业务场景，广泛应用于制造、零售、服务、建筑等行业。用友U8Cloud的MultiRepChooseAction接口存在SQL时间盲注漏洞，攻击者可以通过构造恶意的taskId参数，利用SQL Server的WAITFOR DELAY语句进行时间盲注，从而推断数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3MultiRepChooseAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-8150.html
- https://cn-sec.com/archives/3167360.html
- https://cn-sec.com/archives/3178841.html
- https://github.com/zan8in/wy876-POC
- https://www.ihonker.com/thread-32826-1-1.html
- https://github.com/novysodope/fupo_for_yonyou
