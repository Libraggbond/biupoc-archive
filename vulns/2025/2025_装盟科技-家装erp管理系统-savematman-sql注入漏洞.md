---
title: 装盟科技-家装ERP管理系统 saveMatMan SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: saveMatMan
published: '2025-04-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7iR59NmGAM_RXuRFUfbav0aSyygmPswr1salYDm0wMEOT5zi-llLuaMaa3RPuqwJCjWPCunjxV9q2sxkxHY1BsKKOvD2jEYock2PIBSGls8nAvQ-8kjcIA
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-57615
- https://avd.aliyun.com/detail?id=AVD-2021-896512
- https://avd.aliyun.com/detail?id=AVD-2021-896436
- https://cn-sec.com/archives/4704685.html
- https://ddpoc.com/DVB-2025-9499.html
- https://www.gm7.org/archives/152
- https://ddpoc.com/DVB-2025-9051.html
- https://cn-sec.com/archives/4076042.html
- https://stack.chaitin.com/vuldb/detail/e56e3085-07d1-4ba1-a203-5dc18dce6051
---

# 装盟科技-家装ERP管理系统 saveMatMan SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7iR59NmGAM_RXuRFUfbav0aSyygmPswr1salYDm0wMEOT5zi-llLuaMaa3RPuqwJCjWPCunjxV9q2sxkxHY1BsKKOvD2jEYock2PIBSGls8nAvQ-8kjcIA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：saveMatMan
- **收录日期**：2025-04-18
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2020-57615
- https://avd.aliyun.com/detail?id=AVD-2021-896512
- https://avd.aliyun.com/detail?id=AVD-2021-896436
- https://cn-sec.com/archives/4704685.html
- https://ddpoc.com/DVB-2025-9499.html
- https://www.gm7.org/archives/152
- https://ddpoc.com/DVB-2025-9051.html
- https://cn-sec.com/archives/4076042.html
- https://stack.chaitin.com/vuldb/detail/e56e3085-07d1-4ba1-a203-5dc18dce6051
