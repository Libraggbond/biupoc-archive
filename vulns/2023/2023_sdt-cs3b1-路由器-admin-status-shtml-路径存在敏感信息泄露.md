---
title: SDT-CS3B1 路由器 /admin/status.shtml 路径存在敏感信息泄露
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: ''
product: SDT-CS3B1
published: '2023-03-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8s2xUIHB5cVjhbosJOmaDEdgraD0QBGiYG0XVgPG1FBj8Urrn9Huu1afL6tN1mtuv5f9hBQEpCvbBB-0yxWpehC1InmRK_txiBeuRmaZJ4EifBfzX4BurI9Cwn8eQhw
references:
- https://www.exploit-db.com/exploits/43402
- https://www.exploit-db.com/exploits/43401
- https://www.vulncheck.com/advisories/telesquare-skt-lte-router-sdt-cs3b1-unauthenticated-remote-reboot
- https://nvd.nist.gov/vuln/detail/CVE-2018-12526
- https://www.exploit-db.com/exploits/44736
- https://cve.imfht.com/detail/CVE-2017-3184?lang=en
---

# SDT-CS3B1 路由器 /admin/status.shtml 路径存在敏感信息泄露

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8s2xUIHB5cVjhbosJOmaDEdgraD0QBGiYG0XVgPG1FBj8Urrn9Huu1afL6tN1mtuv5f9hBQEpCvbBB-0yxWpehC1InmRK_txiBeuRmaZJ4EifBfzX4BurI9Cwn8eQhw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：SDT-CS3B1
- **收录日期**：2023-03-22
- **PoC 状态**：Not yet public

## 描述

SDT-CS3B1 路由器/admin/status.shtml文件没有对敏感信息增加鉴权导致了用户可以 无条件访问

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/43402
- https://www.exploit-db.com/exploits/43401
- https://www.vulncheck.com/advisories/telesquare-skt-lte-router-sdt-cs3b1-unauthenticated-remote-reboot
- https://nvd.nist.gov/vuln/detail/CVE-2018-12526
- https://www.exploit-db.com/exploits/44736
- https://cve.imfht.com/detail/CVE-2017-3184?lang=en
