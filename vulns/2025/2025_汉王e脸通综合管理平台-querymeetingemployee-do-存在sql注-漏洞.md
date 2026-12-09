---
title: 汉王e脸通综合管理平台 queryMeetingEmployee.do 存在SQL注⼊漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 汉王
product: 汉王e脸通综合管理平台
published: '2025-07-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/M8io-pRPEe9kD5TiBd3U-Tce0VwGrfrYsc88Gc7R2hyQZaNnQkWKg9EH1B4AE19GatRUZTO_gfi38ZT-tZX62TGh3TiagE8umpNZw7gp_gwkCQvrGDSYFly4gxkIxjb9jAHJhVAf5Fc
references:
- https://mrxn.net/jswz/hanvon-efacego-queryMeetingEmployee-sqli.html
- https://www.ddpoc.com/DVB-2025-10007.html
- https://www.ddpoc.com/DVB-2025-9662.html
- https://cn-sec.com/archives/4363287.html
- https://nosec.org/m/share/5900.html
- https://mrxn.net/jswz/hanvon-efacego-Meeting-sqli.html
---

# 汉王e脸通综合管理平台 queryMeetingEmployee.do 存在SQL注⼊漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/M8io-pRPEe9kD5TiBd3U-Tce0VwGrfrYsc88Gc7R2hyQZaNnQkWKg9EH1B4AE19GatRUZTO_gfi38ZT-tZX62TGh3TiagE8umpNZw7gp_gwkCQvrGDSYFly4gxkIxjb9jAHJhVAf5Fc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：汉王e脸通综合管理平台
- **收录日期**：2025-07-17
- **PoC 状态**：Not yet public

## 描述

汉王e脸通综合管理平台的queryMeetingEmployee.do接⼝存在SQL注⼊漏洞， 攻击者可通过构造 恶意请求参数（ 如⻔禁相关查询字段）注⼊⾮法SQL指令， 绕过系统安全机制直接操作数据库， 可 能导致敏感数据泄露（ 如⻔禁记录 、⼈员信息） 、数据库权限提升或系统控制 。该漏洞源于未对⽤户输⼊进⾏充分过滤和参数化查询处理。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/hanvon-efacego-queryMeetingEmployee-sqli.html
- https://www.ddpoc.com/DVB-2025-10007.html
- https://www.ddpoc.com/DVB-2025-9662.html
- https://cn-sec.com/archives/4363287.html
- https://nosec.org/m/share/5900.html
- https://mrxn.net/jswz/hanvon-efacego-Meeting-sqli.html
