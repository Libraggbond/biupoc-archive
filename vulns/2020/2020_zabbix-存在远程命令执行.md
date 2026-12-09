---
title: Zabbix 存在远程命令执行
cve: ''
severity: 高危
type: 远程命令执行
vendor: zabbix
product: Zabbix
published: '2020-10-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/B51aF-T5owG0zbUeXALeu7fC8DrGPuBKePVlxAT-iqiZQW2faWDJpNXxzdjhF-Qv8xipeqi-feXjFA
references:
- https://support.zabbix.com/browse/ZBX-25016
- https://www.stormshield.com/news/security-alert-zabbix-cve-2024-22116-stormshield-products-response/
- https://nvd.nist.gov/vuln/detail/CVE-2024-22116
- https://github.com/godylockz/CVE-2024-42327
- https://www.exploit-db.com/exploits/50816
- https://horizon3.ai/attack-research/disclosures/cve-2021-27927-csrf-to-rce-chain-in-zabbix/
- https://nvd.nist.gov/vuln/detail/CVE-2021-46088
- https://www.tenable.com/plugins/nessus/102530
- https://medium.com/@0x616163/pivoting-with-devops-tools-abusing-zabbix-877e92bf49c2
- https://blog.vyos.io/remote-code-execution-in-listening-zabbix-agent-cve-2023-32728
- https://www.rapid7.com/db/modules/exploit/multi/http/zabbix_script_exec/
---

# Zabbix 存在远程命令执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/B51aF-T5owG0zbUeXALeu7fC8DrGPuBKePVlxAT-iqiZQW2faWDJpNXxzdjhF-Qv8xipeqi-feXjFA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：Zabbix
- **收录日期**：2020-10-08
- **PoC 状态**：Not yet public

## 描述

Zabbix SIA Zabbix是拉脱维亚Zabbix SIA公司的一套开源的监控系统。 Zabbix SIA zabbix3-proxy 3.0.31之前版本和zabbix3-server 3.0.31之前版本中存在安全漏洞。攻击者可利用该漏洞执行任意代码/命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://support.zabbix.com/browse/ZBX-25016
- https://www.stormshield.com/news/security-alert-zabbix-cve-2024-22116-stormshield-products-response/
- https://nvd.nist.gov/vuln/detail/CVE-2024-22116
- https://github.com/godylockz/CVE-2024-42327
- https://www.exploit-db.com/exploits/50816
- https://horizon3.ai/attack-research/disclosures/cve-2021-27927-csrf-to-rce-chain-in-zabbix/
- https://nvd.nist.gov/vuln/detail/CVE-2021-46088
- https://www.tenable.com/plugins/nessus/102530
- https://medium.com/@0x616163/pivoting-with-devops-tools-abusing-zabbix-877e92bf49c2
- https://blog.vyos.io/remote-code-execution-in-listening-zabbix-agent-cve-2023-32728
- https://www.rapid7.com/db/modules/exploit/multi/http/zabbix_script_exec/
