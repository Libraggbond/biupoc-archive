---
title: PowerJob /appInfo/assert 默认口令漏洞
cve: ''
severity: 严重
type: 默认口令
vendor: powerjob
product: PowerJob
published: '2026-04-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/tl7sjR-W7pL7hziXYSiP-aBPa_JB3N7rc9sPL3aVEoo42c3z6naqZZNZpxoQm10i20bKpBeRk2Y-_uoy6-rqwC8HPY7BGQ
references:
- https://s4e.io/tools/powerjob-default-login-scanner
- https://github.com/PowerJob/PowerJob/pull/822
- https://github.com/PowerJob/PowerJob/issues/1050
- https://github.com/PowerJob/PowerJob/issues/586
- https://www.redpacketsecurity.com/cve-alert-cve-2026-5736-n-a-powerjob/
- https://github.com/Threekiii/Awesome-POC
---

# PowerJob /appInfo/assert 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tl7sjR-W7pL7hziXYSiP-aBPa_JB3N7rc9sPL3aVEoo42c3z6naqZZNZpxoQm10i20bKpBeRk2Y-_uoy6-rqwC8HPY7BGQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：默认口令
- **影响产品**：PowerJob
- **收录日期**：2026-04-10
- **PoC 状态**：Not yet public

## 描述

PowerJob是新一代分布式任务调度与计算平台，由PowerJob开源社区开发维护。该产品提供分布式定时任务调度、分布式计算、MapReduce处理和工作流编排等核心功能，支持在线可视化编排和全链路追踪，广泛应用于企业级数据处理、定时任务调度和分布式计算等场景。PowerJob的 /appInfo/assert 接口存在默认口令漏洞，攻击者可利用预设的用户名和密码直接登录系统，获取系统管理权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://s4e.io/tools/powerjob-default-login-scanner
- https://github.com/PowerJob/PowerJob/pull/822
- https://github.com/PowerJob/PowerJob/issues/1050
- https://github.com/PowerJob/PowerJob/issues/586
- https://www.redpacketsecurity.com/cve-alert-cve-2026-5736-n-a-powerjob/
- https://github.com/Threekiii/Awesome-POC
