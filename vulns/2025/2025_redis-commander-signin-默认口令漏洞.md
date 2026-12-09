---
title: Redis-commander /signin 默认口令漏洞
cve: ''
severity: 高危
type: 默认口令
vendor: redis
product: Redis commander
published: '2025-12-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3veBqGNCFEypGsRyU-_pFmnSBTU3PsyVauxC5EAPY44jG1LQb4s9N7z9ElQ5LQGXgR5xdhnt7vG7yTMaMd36M8ImOhMN
references:
- https://pentest-tools.com/vulnerabilities-exploits/redis-commander-default-login_28234
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/default-logins/redis/redis-commander-default-login.yaml
- https://github.com/joeferner/redis-commander/blob/master/docs/security_checks.md
- https://github.com/joeferner/redis-commander
- https://s4e.io/tools/redis-commander-default-login-scanner
---

# Redis-commander /signin 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3veBqGNCFEypGsRyU-_pFmnSBTU3PsyVauxC5EAPY44jG1LQb4s9N7z9ElQ5LQGXgR5xdhnt7vG7yTMaMd36M8ImOhMN) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：默认口令
- **影响产品**：Redis commander
- **收录日期**：2025-12-05
- **PoC 状态**：Not yet public

## 描述

Redis-commander 是一种用于管理 Redis 数据库的 Web 界面工具。该漏洞存在于 Redis-commander 的默认登录页面 /signin 中，由于默认用户名和密码（admin/admin）未被修改，攻击者可以通过此漏洞登录后台，获取对 Redis 数据库的完全控制权限，可能导致敏感数据泄露和系统被恶意操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://pentest-tools.com/vulnerabilities-exploits/redis-commander-default-login_28234
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/default-logins/redis/redis-commander-default-login.yaml
- https://github.com/joeferner/redis-commander/blob/master/docs/security_checks.md
- https://github.com/joeferner/redis-commander
- https://s4e.io/tools/redis-commander-default-login-scanner
