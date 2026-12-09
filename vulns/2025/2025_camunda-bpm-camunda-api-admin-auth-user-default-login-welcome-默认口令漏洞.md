---
title: Camunda BPM /camunda/api/admin/auth/user/default/login/welcome 默认口令漏洞
cve: ''
severity: 高危
type: HW-2025,默认口令
vendor: ''
product: Camunda BPM
published: '2025-07-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YUsSZORLT9MZX2nRnCAh0AF5SDz4p84SlwS_pTcMoU_zCEkP7p7ZV2uOwLmVFhGeQikT2CfdeLO54X4s60S0LBxzjetTbYp0prwKyyQxjGhh8G83FwxBGMHSLrEUf_9wlR_2lIo
references:
- https://nosec.org/m/share/5888.html
- https://s4e.io/tools/camunda-default-login-scanner
---

# Camunda BPM /camunda/api/admin/auth/user/default/login/welcome 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YUsSZORLT9MZX2nRnCAh0AF5SDz4p84SlwS_pTcMoU_zCEkP7p7ZV2uOwLmVFhGeQikT2CfdeLO54X4s60S0LBxzjetTbYp0prwKyyQxjGhh8G83FwxBGMHSLrEUf_9wlR_2lIo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：HW-2025,默认口令
- **影响产品**：Camunda BPM
- **收录日期**：2025-07-03
- **PoC 状态**：Not yet public

## 描述

Camunda BPM 是一款流行的开源业务流程管理平台，其默认部署存在 demo/demo 默认口令。若未修改，攻击者可登录后台查看业务流程、任务和系统信息，造成安全风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nosec.org/m/share/5888.html
- https://s4e.io/tools/camunda-default-login-scanner
