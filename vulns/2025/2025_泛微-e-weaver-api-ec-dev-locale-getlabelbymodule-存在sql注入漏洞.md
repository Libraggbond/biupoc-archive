---
title: 泛微 E-weaver /api/ec/dev/locale/getLabelByModule 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 泛微
product: 泛微E-weaver
published: '2025-09-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9wwi_A7LA69Y-WKcT05UVHYCSyDxja3kAgiiMeEpTw3OvQkZqNhmfizeJDrpts5CTTpisSc66lSo-482D4jN4zvBX6h6MkoEzFvxsXZS7KaSXFLbS0uSejgIfxo7ELyQV7_caw
references:
- https://github.com/AboSteam/POPC/blob/main/%E6%B3%9B%E5%BE%AEe-cology%E6%8E%A5%E5%8F%A3getLabelByModule%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/weixin_43567873/article/details/137908375
- https://cn-sec.com/archives/2402180.html
- https://ddpoc.com/DVB-2025-10127.html
- https://blog.csdn.net/weixin_43167326/article/details/135713711
- https://github.com/ax1sX/SecurityList/blob/main/Java_OA/EcologyAudit.md
---

# 泛微 E-weaver /api/ec/dev/locale/getLabelByModule 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9wwi_A7LA69Y-WKcT05UVHYCSyDxja3kAgiiMeEpTw3OvQkZqNhmfizeJDrpts5CTTpisSc66lSo-482D4jN4zvBX6h6MkoEzFvxsXZS7KaSXFLbS0uSejgIfxo7ELyQV7_caw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：泛微E-weaver
- **收录日期**：2025-09-03
- **PoC 状态**：Not yet public

## 描述

泛微 E-weaver /api/ec/dev/locale/getLabelByModule存在SQL注入漏洞，攻击者可以利用该漏洞获取数据库敏感信息，进而控制整个系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/AboSteam/POPC/blob/main/%E6%B3%9B%E5%BE%AEe-cology%E6%8E%A5%E5%8F%A3getLabelByModule%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/weixin_43567873/article/details/137908375
- https://cn-sec.com/archives/2402180.html
- https://ddpoc.com/DVB-2025-10127.html
- https://blog.csdn.net/weixin_43167326/article/details/135713711
- https://github.com/ax1sX/SecurityList/blob/main/Java_OA/EcologyAudit.md
