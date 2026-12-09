---
title: MapProxy存在本地文件包含漏洞
cve: ''
severity: 中危
type: 本地文件包含
vendor: mapproxy
product: MapProxy
published: '2025-08-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/QlDDNEwn5rEOtBy17ejL2g_l4dUHcL4-V3JM69aZg24DPUL6FxdMgrP40TbTeKOsUDxmiLfFg3g6XjYmlCMqVis
references:
- https://security.snyk.io/package/pip/MapProxy/1.13.0
- https://s4e.io/tools/mapproxy-local-file-inclusion-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/mapproxy-file-read.yaml
- https://cve.imfht.com/poc_detail/7ba261839b34229dcc304b0f5d5aa0a5b8841d68
- https://www.ddpoc.com/DVB-2025-9949.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
---

# MapProxy存在本地文件包含漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QlDDNEwn5rEOtBy17ejL2g_l4dUHcL4-V3JM69aZg24DPUL6FxdMgrP40TbTeKOsUDxmiLfFg3g6XjYmlCMqVis) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：本地文件包含
- **影响产品**：MapProxy
- **收录日期**：2025-08-19
- **PoC 状态**：Not yet public

## 描述

MapProxy对X-Forwarded头的验证和处理不当，攻击者可构造file:// URL，绕过访问控制，通过本地文件包含漏洞读取本地文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://security.snyk.io/package/pip/MapProxy/1.13.0
- https://s4e.io/tools/mapproxy-local-file-inclusion-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/mapproxy-file-read.yaml
- https://cve.imfht.com/poc_detail/7ba261839b34229dcc304b0f5d5aa0a5b8841d68
- https://www.ddpoc.com/DVB-2025-9949.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
