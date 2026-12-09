---
title: 金华迪加 现场大屏互动系统 /mobile/index.php存在未授权SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 金华迪加
published: '2025-04-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/F-c0P1YpjToq-FsPBcmJLWHzRVZ6xg97SSyAtIOku3DD59ZGNqm4PxEXLXRTf4W5ok34589SITh9EKLyRd9goC_jOAqo130drk2yMil04EBr2WzyI-5AfZyGkaAefiLv7z-06QGXrsxgl9FTt92ROw
references:
- https://www.ddpoc.com/DVB-2025-9044.html
- https://ddpoc.com/DVB-2025-9045.html
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://cn-sec.com/archives/3933087.html
---

# 金华迪加 现场大屏互动系统 /mobile/index.php存在未授权SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/F-c0P1YpjToq-FsPBcmJLWHzRVZ6xg97SSyAtIOku3DD59ZGNqm4PxEXLXRTf4W5ok34589SITh9EKLyRd9goC_jOAqo130drk2yMil04EBr2WzyI-5AfZyGkaAefiLv7z-06QGXrsxgl9FTt92ROw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：金华迪加
- **收录日期**：2025-04-03
- **PoC 状态**：Not yet public

## 描述

金华迪加现场大屏互动系统的 /mobile/index.php 接口存在SQL注入漏洞，攻击者可通过构造恶意请求参数（如音乐路径或ID）注入非法SQL指令，可能导致数据库信息泄露、数据篡改或服务端权限沦陷。该漏洞源于未对用户输入进行严格过滤或参数化查询，属于典型的后端安全缺陷，需紧急修补以避免业务风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-9044.html
- https://ddpoc.com/DVB-2025-9045.html
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://cn-sec.com/archives/3933087.html
