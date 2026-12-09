---
title: Synway SMG网关管理软件 /en/9-2radius.php 命令执行漏洞
cve: ''
severity: 高危
type: AI,命令执行
vendor: ''
product: Synway SMG网关管理软件
published: '2025-04-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/P1aSjY4no4i3VGJTVcXVA42xV5I_tiuujcwxwOl5a7xHad9s4zCh8sokTNl0r5oyOcLKx_mO0H25xETYIm5MoQoWyd1azgALmNz0y5pRaNJxLDbYr3Hsgoh_hIo
references:
- https://mrxn.net/jswz/synway-9-2radius-rce.html
- https://ddpoc.com/DVB-2025-9034.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-71284
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/synway/synwaysmg-radius-rce.yaml
- https://vuldb.com/vuln/360334
- https://www.thehackerwire.com/synway-smg-gateway-rce-via-unauthenticated-os-command-injection/
- https://vulmon.com/vulnerabilitydetails?qid=CVE-2025-71284
---

# Synway SMG网关管理软件 /en/9-2radius.php 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/P1aSjY4no4i3VGJTVcXVA42xV5I_tiuujcwxwOl5a7xHad9s4zCh8sokTNl0r5oyOcLKx_mO0H25xETYIm5MoQoWyd1azgALmNz0y5pRaNJxLDbYr3Hsgoh_hIo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：AI,命令执行
- **影响产品**：Synway SMG网关管理软件
- **收录日期**：2025-04-25
- **PoC 状态**：Not yet public

## 描述

三汇SMG 网关管理软件是与三汇SMG系列数字网关产品配套的管理工具，是一款高效、稳定、易用的网关管理软件。由于 9-2radius.php 参数 slave 的处理不当，导致命令注入问题，攻击者可以通过远程发起攻击，执行任意系统命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/synway-9-2radius-rce.html
- https://ddpoc.com/DVB-2025-9034.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-71284
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/synway/synwaysmg-radius-rce.yaml
- https://vuldb.com/vuln/360334
- https://www.thehackerwire.com/synway-smg-gateway-rce-via-unauthenticated-os-command-injection/
- https://vulmon.com/vulnerabilitydetails?qid=CVE-2025-71284
