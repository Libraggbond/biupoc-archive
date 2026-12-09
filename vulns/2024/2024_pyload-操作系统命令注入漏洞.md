---
title: pyLoad 操作系统命令注入漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: pyload
product: Pyload
published: '2024-10-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/sys1crpT1FPoBK3weyRpgTItpvOMTSBh121A9EdFUM3bdjgckSYvD8US0e8yGeVYWGaEKtcpnQM7ZCggfA7g2w
references: []
---

# pyLoad 操作系统命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sys1crpT1FPoBK3weyRpgTItpvOMTSBh121A9EdFUM3bdjgckSYvD8US0e8yGeVYWGaEKtcpnQM7ZCggfA7g2w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：Pyload
- **收录日期**：2024-10-28
- **PoC 状态**：Not yet public

## 描述

pyLoad是pyLoad开源的一个用 Python 编写的免费开源下载管理器。 pyLoad 0.5.0版本存在操作系统命令注入漏洞，该漏洞源于不当的权限处理，允许攻击者通过更改下载文件夹为/scripts路径并使用/flashgot API下载可执行文件,来实现远程代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
