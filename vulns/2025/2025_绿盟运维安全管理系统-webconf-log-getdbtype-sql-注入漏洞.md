---
title: 绿盟运维安全管理系统 /webconf/log/getDBType SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 绿盟
product: 绿盟运维安全管理系统
published: '2025-11-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/a0M-z-lFoSTd8gKh9KTQeJjAwP-cZIbcTP55FVvFbyIImHoI87eCI-uUmbVgmPLRNzU2y1sfZoiMYBiXZlgOVotjQ3P-i9VEXfwPC56z065618MY5GHebMk67t0bQyz9Sg
references:
- https://www.nsfocus.com.cn/html/2023/592_0908/73.html
- https://xjzx.ccit.edu.cn/info/1013/2327.htm
- https://www.gm7.org/archives/1189
- https://github.com/passwa11/2023Hvv_
---

# 绿盟运维安全管理系统 /webconf/log/getDBType SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/a0M-z-lFoSTd8gKh9KTQeJjAwP-cZIbcTP55FVvFbyIImHoI87eCI-uUmbVgmPLRNzU2y1sfZoiMYBiXZlgOVotjQ3P-i9VEXfwPC56z065618MY5GHebMk67t0bQyz9Sg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：绿盟运维安全管理系统
- **收录日期**：2025-11-07
- **PoC 状态**：Not yet public

## 描述

绿盟运维安全管理系统在其接口 getDBType 中存在SQL注入漏洞，攻击者可以通过构造恶意的SQL语句，获取数据库中的敏感信息，甚至可能导致数据库被完全控制。此漏洞可能会对系统的安全性和数据完整性造成严重威胁。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.nsfocus.com.cn/html/2023/592_0908/73.html
- https://xjzx.ccit.edu.cn/info/1013/2327.htm
- https://www.gm7.org/archives/1189
- https://github.com/passwa11/2023Hvv_
