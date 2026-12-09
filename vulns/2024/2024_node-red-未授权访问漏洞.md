---
title: Node-Red 未授权访问漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: Node-RED
published: '2024-12-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nj02Ab2OC4inpZj6hKbKWh5earM6aAFxSKqKbvEd4U-qSJ2qzDc8ZsWlpZrk4To2Ildr7Wa2fTYW
references:
- https://www.gm7.org/archives/102151
- https://security.zone.ci/secarticles/wx/532653.html
- https://www.ddpoc.com/DVB-2022-3205.html
- https://avd.aliyun.com/detail?id=AVD-02021-0275
- https://security.zone.ci/aliyun/ali_nonvd/262728.html
- https://zone.ci/aliyun/ali_highrisk/11701.html
- https://zeropath.com/blog/node-red-unauthenticated-rce-cve-2025-41656
- https://pentest-tools.com/vulnerabilities-exploits/node-red-unauthenticated-access_29138
- https://www.sentinelone.com/vulnerability-database/cve-2025-41656/
- https://www.ddpoc.com/DVB-2021-2554.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/Node-RED-ui_base-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
---

# Node-Red 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nj02Ab2OC4inpZj6hKbKWh5earM6aAFxSKqKbvEd4U-qSJ2qzDc8ZsWlpZrk4To2Ildr7Wa2fTYW) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Node-RED
- **收录日期**：2024-12-09
- **PoC 状态**：Not yet public

## 描述

由于 Node-RED 应用程序未强制执行任何类型的身份验证，因此可以未授权公开访问，攻击者通过组合特定的Flows以在目标系统上执行任意命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.gm7.org/archives/102151
- https://security.zone.ci/secarticles/wx/532653.html
- https://www.ddpoc.com/DVB-2022-3205.html
- https://avd.aliyun.com/detail?id=AVD-02021-0275
- https://security.zone.ci/aliyun/ali_nonvd/262728.html
- https://zone.ci/aliyun/ali_highrisk/11701.html
- https://zeropath.com/blog/node-red-unauthenticated-rce-cve-2025-41656
- https://pentest-tools.com/vulnerabilities-exploits/node-red-unauthenticated-access_29138
- https://www.sentinelone.com/vulnerability-database/cve-2025-41656/
- https://www.ddpoc.com/DVB-2021-2554.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/Node-RED-ui_base-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
