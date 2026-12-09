---
title: Avaya Aura Device Services /PhoneBackup/ 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: avaya
product: Avaya Aura Device Services
published: '2023-09-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/cXgs4aH0OT9_R6lNtGWorHNI42e_z7D_LTruBQuKSpX3lEjHQluixO1sDievdF4M5lRxszQJ_k7wEeFxKRWR3owA-F86AyJGM8-Optn1fyfd-q9LmEs-5IQ
references:
- https://www.assetnote.io/resources/research/rce-in-avaya-aura-device-services
- https://www.deepwatch.com/labs/customer-advisory-awareness-deepwatch-observes-unauthenticated-remote-code-execution-vulnerability-exploitation-in-avaya-aura-device-services/
- https://www.ddpoc.com/DVB-2023-4625.html
- https://cn-sec.com/archives/2529886.html
- https://github.com/pizza-power/CVE-2023-3722
- https://vulners.com/nuclei/NUCLEI:CVE-2023-3722
- https://s4e.io/tools/avaya-aura-device-services-os-command-injection-cve-2023-3722
- https://download.avaya.com/css/public/documents/101076366
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2023/CVE-2023-3722.yaml
- https://pentest-tools.com/vulnerabilities-exploits/avaya-aura-device-services-os-command-injection_27221
---

# Avaya Aura Device Services /PhoneBackup/ 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cXgs4aH0OT9_R6lNtGWorHNI42e_z7D_LTruBQuKSpX3lEjHQluixO1sDievdF4M5lRxszQJ_k7wEeFxKRWR3owA-F86AyJGM8-Optn1fyfd-q9LmEs-5IQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：Avaya Aura Device Services
- **收录日期**：2023-09-06
- **PoC 状态**：Not yet public

## 描述

Avaya Aura Device Services是美国Avaya公司的一个应用软件。提供一个管理 Avaya 端点功能。 Avaya Aura Device Services 由于 WebDAV 配置问题，可以导致任意文件上传漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.assetnote.io/resources/research/rce-in-avaya-aura-device-services
- https://www.deepwatch.com/labs/customer-advisory-awareness-deepwatch-observes-unauthenticated-remote-code-execution-vulnerability-exploitation-in-avaya-aura-device-services/
- https://www.ddpoc.com/DVB-2023-4625.html
- https://cn-sec.com/archives/2529886.html
- https://github.com/pizza-power/CVE-2023-3722
- https://vulners.com/nuclei/NUCLEI:CVE-2023-3722
- https://s4e.io/tools/avaya-aura-device-services-os-command-injection-cve-2023-3722
- https://download.avaya.com/css/public/documents/101076366
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2023/CVE-2023-3722.yaml
- https://pentest-tools.com/vulnerabilities-exploits/avaya-aura-device-services-os-command-injection_27221
