---
title: Cloudlog /index.php/oqrs/get_station_info SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: magicbug
product: Cloudlog
published: '2025-03-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dbZ4Uk2WyBd9XWVB176Vt5SXzh7a0O7YAC4SyQLtS_0buZhv-oa5RD_O31ldlZy8a40ZV_PqaXnsJ5yQR9d5m5OI8dTgIKeRp8lWYj5R5FmE8ZQ
references:
- https://nvd.nist.gov/vuln/detail/CVE-2024-48255
- https://nvd.nist.gov/vuln/detail/CVE-2024-45999
- https://chiggerlor.substack.com/p/unauthenticated-sql-injection-in-9a3
- https://github.com/magicbug/Cloudlog
- https://pentest-tools.com/vulnerabilities-exploits/cloudlog-sql-injection_29290
- https://radar.offseq.com/threat/cve-2024-48255-na-5e20767c
- https://cert.kenet.or.ke/cve-2024-48255-cloudlog-oqrs-php-sql-injection-vulnerability
- https://www.cvedetails.com/cve/CVE-2024-45999/
- https://cn-sec.com/archives/3286234.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/Cloudlog/Cloudlog%E7%B3%BB%E7%BB%9Frequest_form%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# Cloudlog /index.php/oqrs/get_station_info SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dbZ4Uk2WyBd9XWVB176Vt5SXzh7a0O7YAC4SyQLtS_0buZhv-oa5RD_O31ldlZy8a40ZV_PqaXnsJ5yQR9d5m5OI8dTgIKeRp8lWYj5R5FmE8ZQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：Cloudlog
- **收录日期**：2025-03-07
- **PoC 状态**：Not yet public

## 描述

Cloudlog是一个自托管的PHP应用程序，允许您在任何地方记录业余无线电联系人。你所需要的只是一个网络浏览器和活跃的互联网连接。攻击者除了可以利用 SQL 注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2024-48255
- https://nvd.nist.gov/vuln/detail/CVE-2024-45999
- https://chiggerlor.substack.com/p/unauthenticated-sql-injection-in-9a3
- https://github.com/magicbug/Cloudlog
- https://pentest-tools.com/vulnerabilities-exploits/cloudlog-sql-injection_29290
- https://radar.offseq.com/threat/cve-2024-48255-na-5e20767c
- https://cert.kenet.or.ke/cve-2024-48255-cloudlog-oqrs-php-sql-injection-vulnerability
- https://www.cvedetails.com/cve/CVE-2024-45999/
- https://cn-sec.com/archives/3286234.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/Cloudlog/Cloudlog%E7%B3%BB%E7%BB%9Frequest_form%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
