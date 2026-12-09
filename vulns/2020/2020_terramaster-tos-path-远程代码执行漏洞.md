---
title: TerraMaster TOS path 远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: terra-master
product: TerraMaster TOS
published: '2020-12-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TCCR7_iyyYJieEJbYEfbRXu9zXKQkBQGh8yLorSJY60yGYpk7_0s9wIh59zdNtwenL8NHv9RfttoGaPZpqk9YzQZXN1R90s7
references:
- https://github.com/Threekiii/Awesome-POC/blob/master/Web%E5%BA%94%E7%94%A8%E6%BC%8F%E6%B4%9E/TerraMaster%20TOS%20createRaid%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%20CVE-2022-24989.md
- https://security.zone.ci/aliyun/ali_nvd/105694.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/TerraMaster-TOS-makecvs.php-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2020-28188.md
- https://www.exploit-db.com/exploits/50635
- https://www.sxxdckj.com/cms/a/TerraMaster-TOS-duo-ge-lou-dong-tong-gao.html
- https://avd.aliyun.com/detail?id=AVD-2022-24989
- https://www.ihteam.net/advisory/terramaster-tos-multiple-vulnerabilities/
- https://avd.aliyun.com/detail?id=AVD-2022-24990
- https://www.exploit-db.com/exploits/49330
- https://www.sentinelone.com/vulnerability-database/cve-2020-28188/
- https://pwn.ai/blog/cve-2022-24990-terrmaster-tos-unauthenticated-remote-command-execution-via-php-object-instantiation
---

# TerraMaster TOS path 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TCCR7_iyyYJieEJbYEfbRXu9zXKQkBQGh8yLorSJY60yGYpk7_0s9wIh59zdNtwenL8NHv9RfttoGaPZpqk9YzQZXN1R90s7) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：TerraMaster TOS
- **收录日期**：2020-12-24
- **PoC 状态**：Not yet public

## 描述

Remote Command Execution (RCE) vulnerability in TerraMaster TOS <= 4.2.06 allow remote unauthenticated attackers to inject OS commands via /include/makecvs.php in Event parameter.

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Awesome-POC/blob/master/Web%E5%BA%94%E7%94%A8%E6%BC%8F%E6%B4%9E/TerraMaster%20TOS%20createRaid%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%20CVE-2022-24989.md
- https://security.zone.ci/aliyun/ali_nvd/105694.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/TerraMaster-TOS-makecvs.php-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2020-28188.md
- https://www.exploit-db.com/exploits/50635
- https://www.sxxdckj.com/cms/a/TerraMaster-TOS-duo-ge-lou-dong-tong-gao.html
- https://avd.aliyun.com/detail?id=AVD-2022-24989
- https://www.ihteam.net/advisory/terramaster-tos-multiple-vulnerabilities/
- https://avd.aliyun.com/detail?id=AVD-2022-24990
- https://www.exploit-db.com/exploits/49330
- https://www.sentinelone.com/vulnerability-database/cve-2020-28188/
- https://pwn.ai/blog/cve-2022-24990-terrmaster-tos-unauthenticated-remote-command-execution-via-php-object-instantiation
