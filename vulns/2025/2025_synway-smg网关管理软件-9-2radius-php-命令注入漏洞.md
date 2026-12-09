---
title: Synway SMG网关管理软件 9-2radius.php 命令注入漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: Synway SMG
published: '2025-04-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3VgtXhwB_Dkd0kfhkR4Mah2swr5fwykKfR6RMcUNxXefyjolW20-7Y4Q-rpDT2LZaeoFpKxmwvkVic_qninMlU8D-ZK3oWoGzN4hVv51QglvhbGokObAuQ
references:
- https://mrxn.net/jswz/synway-9-2radius-rce.html
- https://ddpoc.com/DVB-2025-9034.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-71284
- https://www.vulncheck.com/advisories/synway-smg-gateway-management-software-os-command-injection-via-radius-address
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/synway/synwaysmg-radius-rce.yaml
- https://www.thehackerwire.com/synway-smg-gateway-rce-via-unauthenticated-os-command-injection/
- https://vuldb.com/vuln/360334
---

# Synway SMG网关管理软件 9-2radius.php 命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3VgtXhwB_Dkd0kfhkR4Mah2swr5fwykKfR6RMcUNxXefyjolW20-7Y4Q-rpDT2LZaeoFpKxmwvkVic_qninMlU8D-ZK3oWoGzN4hVv51QglvhbGokObAuQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：Synway SMG
- **收录日期**：2025-04-02
- **PoC 状态**：Not yet public

## 描述

三汇SMG系列模拟语音网关产品可用于连接传统电话机、传真机和PBX到基于IP的电话网络，SMG模拟网关为IP呼叫中心和多分支机构提供功能强大、稳定可靠和高性价比的VoIP解决方案。由于9-2radius.php 参数 slave 的处理不当，导致命令注入问题，攻击者可以通过远程发起攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/synway-9-2radius-rce.html
- https://ddpoc.com/DVB-2025-9034.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-71284
- https://www.vulncheck.com/advisories/synway-smg-gateway-management-software-os-command-injection-via-radius-address
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/synway/synwaysmg-radius-rce.yaml
- https://www.thehackerwire.com/synway-smg-gateway-rce-via-unauthenticated-os-command-injection/
- https://vuldb.com/vuln/360334
