---
title: D-Link Central WiFi Manager CWM100 username 远程代码执行漏洞
cve: ''
severity: 高危
type: Code-execution
vendor: d-link
product: D-Link
published: '2024-06-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qP-gtz2xF0UTG5GWbuBpwt8OjwXqOc7P_V2xZqLW8CsSMNa45NFSlGEhl3fvtF88NCdvZrK_gZUrqyvqbmVSlrZWJ3OqWCOAysivBW6j79UfxGpwAAlTWoM2s0_glW0
references:
- https://www.rapid7.com/db/modules/exploit/windows/http/dlink_central_wifimanager_rce/
- https://nvd.nist.gov/vuln/detail/cve-2019-13372
- https://github.com/rapid7/metasploit-framework/blob/master/modules/exploits/windows/http/dlink_central_wifimanager_rce.rb
- https://cve.yack.one/products/dlink:central-wifimanager
- https://db.gcve.eu/vuln/cve-2019-13372
- https://securityvulnerability.io/vulnerability/CVE-2019-13372
- https://supportannouncement.us.dlink.com/announcement/publication.aspx?name=SAP10117
- https://unh3x.github.io/2019/02/21/D-link-(CWM-100)-Multiple-Vulnerabilities/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2019/CVE-2019-13372.yaml
- https://unh3x.github.io/2019/02/21/D-link-%28CWM-100%29-Multiple-Vulnerabilities.md
- https://packetstormsecurity.com/files/158904/D-Link-Central-WiFi-Manager-CWM-100-Remote-Code-Execution.html
---

# D-Link Central WiFi Manager CWM100 username 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qP-gtz2xF0UTG5GWbuBpwt8OjwXqOc7P_V2xZqLW8CsSMNa45NFSlGEhl3fvtF88NCdvZrK_gZUrqyvqbmVSlrZWJ3OqWCOAysivBW6j79UfxGpwAAlTWoM2s0_glW0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：D-Link
- **收录日期**：2024-06-21
- **PoC 状态**：Not yet public

## 描述

D-Link Central WiFi Manager CWM(100)中存在远程代码执行漏洞，该漏洞是由于对cookie username数据验证不当导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.rapid7.com/db/modules/exploit/windows/http/dlink_central_wifimanager_rce/
- https://nvd.nist.gov/vuln/detail/cve-2019-13372
- https://github.com/rapid7/metasploit-framework/blob/master/modules/exploits/windows/http/dlink_central_wifimanager_rce.rb
- https://cve.yack.one/products/dlink:central-wifimanager
- https://db.gcve.eu/vuln/cve-2019-13372
- https://securityvulnerability.io/vulnerability/CVE-2019-13372
- https://supportannouncement.us.dlink.com/announcement/publication.aspx?name=SAP10117
- https://unh3x.github.io/2019/02/21/D-link-(CWM-100)-Multiple-Vulnerabilities/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2019/CVE-2019-13372.yaml
- https://unh3x.github.io/2019/02/21/D-link-%28CWM-100%29-Multiple-Vulnerabilities.md
- https://packetstormsecurity.com/files/158904/D-Link-Central-WiFi-Manager-CWM-100-Remote-Code-Execution.html
