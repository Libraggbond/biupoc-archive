---
title: 智联云采 SRM2.0 /adpweb/static/..;/a/db/dbBackupScheme/restore 命令执行漏洞
cve: ''
severity: 高危
type: 命令执行
vendor: ''
product: 智联云采SRM2.0
published: '2025-12-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SyWwywqCq1hl5UNCwlzTA-tBCL_fx1mkhN1D47DuxHkEZJVx9emCNbRc-HQsWwulsaMwZUiQwWTmCq10of9vAst8JSvh8Qsfx9MVSH5NU1KcecpdxNZDuG7M4YoHTIKBG_yqCj-_whr4pyQ6x48
references:
- https://ddpoc.com/DVB-2025-10292.html
---

# 智联云采 SRM2.0 /adpweb/static/..;/a/db/dbBackupScheme/restore 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SyWwywqCq1hl5UNCwlzTA-tBCL_fx1mkhN1D47DuxHkEZJVx9emCNbRc-HQsWwulsaMwZUiQwWTmCq10of9vAst8JSvh8Qsfx9MVSH5NU1KcecpdxNZDuG7M4YoHTIKBG_yqCj-_whr4pyQ6x48) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：命令执行
- **影响产品**：智联云采SRM2.0
- **收录日期**：2025-12-12
- **PoC 状态**：Not yet public

## 描述

智联云采 SRM2.0 存在远程命令执行漏洞，攻击者可以通过向 /adpweb/static/..;/a/db/dbBackupScheme/restore接口发送特制的请求，利用文件名参数中的命令注入，执行任意系统命令。此漏洞可能导致服务器被完全控制，敏感数据泄露或系统服务中断。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2025-10292.html
