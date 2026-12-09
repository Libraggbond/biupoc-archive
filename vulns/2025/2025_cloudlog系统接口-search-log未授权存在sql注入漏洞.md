---
title: Cloudlog系统接口 search_log未授权存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: magicbug
product: Cloudlog
published: '2025-03-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YsYbB1O_yBLsvD1LAT_4qhXQIFIz70njVXhI_zUg-i8KiOkZXmukkBOfOLSYPKTU0tMbv8Io9UP3ZW__tiATV2ZNHCf6OCGG93BbMeK7i6dFRdy_PziHvA
references:
- https://www.ddpoc.com/DVB-2025-8964.html
- https://github.com/Sec-Fork/POC-20250106/blob/main/Cloudlog/Cloudlog%E7%B3%BB%E7%BB%9Frequest_form%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2025-8963.html
- https://github.com/laoa1573/wy876/blob/main/wpoc/Cloudlog/Cloudlog%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3delete_oqrs_line%E6%9C%AA%E6%8E%88%E6%9D%83SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3286234.html
- https://www.ddpoc.com/DVB-2025-8956.html
- https://www.ddpoc.com/DVB-2025-8983.html
- https://ddpoc.com/DVB-2024-8320.html
- https://pentest-tools.com/vulnerabilities-exploits/cloudlog-sql-injection_29290
- https://github.com/advisories/GHSA-qxv4-g9hq-r87f
---

# Cloudlog系统接口 search_log未授权存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YsYbB1O_yBLsvD1LAT_4qhXQIFIz70njVXhI_zUg-i8KiOkZXmukkBOfOLSYPKTU0tMbv8Io9UP3ZW__tiATV2ZNHCf6OCGG93BbMeK7i6dFRdy_PziHvA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Cloudlog
- **收录日期**：2025-03-14
- **PoC 状态**：Not yet public

## 描述

Cloudlog search_log 接口存在未授权SQL注入漏洞，未经身份验证的远程攻击者除了可以利用 SQL注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-8964.html
- https://github.com/Sec-Fork/POC-20250106/blob/main/Cloudlog/Cloudlog%E7%B3%BB%E7%BB%9Frequest_form%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2025-8963.html
- https://github.com/laoa1573/wy876/blob/main/wpoc/Cloudlog/Cloudlog%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3delete_oqrs_line%E6%9C%AA%E6%8E%88%E6%9D%83SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3286234.html
- https://www.ddpoc.com/DVB-2025-8956.html
- https://www.ddpoc.com/DVB-2025-8983.html
- https://ddpoc.com/DVB-2024-8320.html
- https://pentest-tools.com/vulnerabilities-exploits/cloudlog-sql-injection_29290
- https://github.com/advisories/GHSA-qxv4-g9hq-r87f
