---
title: Xiaozhi ESP32 Server Java 注入漏洞
cve: ''
severity: 中危
type: 其他
vendor: ''
product: Xiaozhi ESP32
published: '2025-04-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VYkrJpnSW7UfCRUCqyj7eVDZdoJggYD6GWV0xvxZ1NnmZjNjIDE3Zp1nl3PTh6OD5j9HGMfDv5_-fCMSmLlp
references:
- https://github.com/joey-zhou/xiaozhi-esp32-server-java/issues/143
- https://github.com/advisories/GHSA-pfr4-hcrh-5w35
- https://nvd.nist.gov/vuln/detail/CVE-2025-3382
- https://access.redhat.com/security/cve/cve-2025-3382
- https://dbugs.ptsecurity.com/vulnerability/PT-2025-15292
- https://cert.kenet.or.ke/cve-2025-3382-joey-zhou-xiaozhi-esp32-server-java-sql-injection-vulnerability
- https://www.redpacketsecurity.com/cve_alert_cve-2025-3382/
- https://github.com/joey-zhou/xiaozhi-esp32-server-java
- https://github.com/exp3n5ive/Vul/blob/main/xiaozhi-sqli/xiaozhi-sqli.md
---

# Xiaozhi ESP32 Server Java 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VYkrJpnSW7UfCRUCqyj7eVDZdoJggYD6GWV0xvxZ1NnmZjNjIDE3Zp1nl3PTh6OD5j9HGMfDv5_-fCMSmLlp) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：Xiaozhi ESP32
- **收录日期**：2025-04-10
- **PoC 状态**：Not yet public

## 描述

Xiaozhi ESP32 Server Java是joey个人开发者的一个 Java 企业级管理平台。 Xiaozhi ESP32 Server Java存在注入漏洞，该漏洞源于对参数state的错误操作会导致SQL注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/joey-zhou/xiaozhi-esp32-server-java/issues/143
- https://github.com/advisories/GHSA-pfr4-hcrh-5w35
- https://nvd.nist.gov/vuln/detail/CVE-2025-3382
- https://access.redhat.com/security/cve/cve-2025-3382
- https://dbugs.ptsecurity.com/vulnerability/PT-2025-15292
- https://cert.kenet.or.ke/cve-2025-3382-joey-zhou-xiaozhi-esp32-server-java-sql-injection-vulnerability
- https://www.redpacketsecurity.com/cve_alert_cve-2025-3382/
- https://github.com/joey-zhou/xiaozhi-esp32-server-java
- https://github.com/exp3n5ive/Vul/blob/main/xiaozhi-sqli/xiaozhi-sqli.md
