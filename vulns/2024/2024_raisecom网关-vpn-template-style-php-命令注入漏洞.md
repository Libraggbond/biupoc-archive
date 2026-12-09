---
title: RAISECOM网关 vpn_template_style.php 命令注入漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: RAISECOM
published: '2024-08-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/er_PGODWAkEJm3SfR7BPPtIhSa8Kuc-5zhlVY71EYiE5FEa4-Zb2m9j5y6B8gogmOZOJtvd3vkspEvEK2U7GE5Mty2iSsanCyd8mlkK6bbUXPQY
references:
- https://avd.aliyun.com/detail?id=AVD-2025-1536
- https://www.ddpoc.com/DVB-2024-8303.html
- https://cve.imfht.com/detail/CVE-2024-7470
- https://nvd.nist.gov/vuln/detail/CVE-2025-1536
- https://pentest-tools.com/vulnerabilities-exploits/raisecom-gateway-vpn-template-stylephp-remote-command-execution_27285
- https://github.com/projectdiscovery/nuclei-templates/issues/11864
- https://vuldb.com/vuln/296476
- https://www.sentinelone.com/vulnerability-database/cve-2025-1536/
- https://avd.aliyun.com/detail?id=AVD-2024-7470
- https://www.fortiguard.com/encyclopedia/ips/59274
---

# RAISECOM网关 vpn_template_style.php 命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/er_PGODWAkEJm3SfR7BPPtIhSa8Kuc-5zhlVY71EYiE5FEa4-Zb2m9j5y6B8gogmOZOJtvd3vkspEvEK2U7GE5Mty2iSsanCyd8mlkK6bbUXPQY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：RAISECOM
- **收录日期**：2024-08-07
- **PoC 状态**：Not yet public

## 描述

Raisecom MSG1200等都是中国瑞斯达康（Raisecom）公司的一款千兆融合网关。 Raisecom MSG1200、Raisecom MSG2100E、Raisecom MSG2200和Raisecom MSG2300 3.90版本存在操作系统命令注入漏洞，该漏洞源于文件/vpn/vpn_template_style.php的参数template/stylenum会导致操作系统命令注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2025-1536
- https://www.ddpoc.com/DVB-2024-8303.html
- https://cve.imfht.com/detail/CVE-2024-7470
- https://nvd.nist.gov/vuln/detail/CVE-2025-1536
- https://pentest-tools.com/vulnerabilities-exploits/raisecom-gateway-vpn-template-stylephp-remote-command-execution_27285
- https://github.com/projectdiscovery/nuclei-templates/issues/11864
- https://vuldb.com/vuln/296476
- https://www.sentinelone.com/vulnerability-database/cve-2025-1536/
- https://avd.aliyun.com/detail?id=AVD-2024-7470
- https://www.fortiguard.com/encyclopedia/ips/59274
