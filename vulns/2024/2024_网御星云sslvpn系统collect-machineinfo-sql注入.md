---
title: 网御星云SSLVPN系统collect_machineinfo SQL注入
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 网御星云
published: '2024-07-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/UnilPOwDqOAvO_O6m36f4tKTX5oysaLdEwFyFois9PCv9lQ586oQWtJvVMu-X_U4oNKvrjZGVYezt_IXSF5VjzdHM9UqFT5Fice6hnK_PyU
references:
- https://www.ddpoc.com/DVB-2024-7548.html
---

# 网御星云SSLVPN系统collect_machineinfo SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UnilPOwDqOAvO_O6m36f4tKTX5oysaLdEwFyFois9PCv9lQ586oQWtJvVMu-X_U4oNKvrjZGVYezt_IXSF5VjzdHM9UqFT5Fice6hnK_PyU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：网御星云
- **收录日期**：2024-07-17
- **PoC 状态**：Not yet public

## 描述

在authcenter的ngx_auth_client_id_collect_process函数中，存在SQL注⼊漏洞。通过特殊构造的攻击利用，可以实现远程代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-7548.html
