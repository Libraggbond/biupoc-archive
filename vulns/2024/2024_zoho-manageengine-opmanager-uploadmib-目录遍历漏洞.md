---
title: Zoho ManageEngine OpManager UploadMib 目录遍历漏洞
cve: ''
severity: 高危
type: Dir-traversal
vendor: ''
product: Gin
published: '2024-03-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/sto4ACQuJVrx8cyxWOriDY9BRsa9GEzuGvCa6qsSPTshz5A61v7Z3rMVV_20QU7FW-BGwSWgwlaNRb89Wvfyves1dCIgVBOCQjKKKoU
references:
- https://nvd.nist.gov/vuln/detail/CVE-2023-47211
- https://www.manageengine.com/itom/advisory/cve-2023-47211.html
- https://www.talosintelligence.com/vulnerability_reports/TALOS-2023-1851
- https://www.tenable.com/plugins/nessus/187974
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2023/CVE-2023-47211.yaml
- https://access.redhat.com/security/cve/cve-2023-47211
- https://www.nsfocus.net/vulndb/92336
- https://avd.aliyun.com/product?prod=manageengine_opmanager
---

# Zoho ManageEngine OpManager UploadMib 目录遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sto4ACQuJVrx8cyxWOriDY9BRsa9GEzuGvCa6qsSPTshz5A61v7Z3rMVV_20QU7FW-BGwSWgwlaNRb89Wvfyves1dCIgVBOCQjKKKoU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Dir-traversal
- **影响产品**：Gin
- **收录日期**：2024-03-14
- **PoC 状态**：Not yet public

## 描述

Zoho ManageEngine OpManager UploadMib存在目录遍历漏洞。此漏洞是由于uploadMib接口对接收的文件缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2023-47211
- https://www.manageengine.com/itom/advisory/cve-2023-47211.html
- https://www.talosintelligence.com/vulnerability_reports/TALOS-2023-1851
- https://www.tenable.com/plugins/nessus/187974
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2023/CVE-2023-47211.yaml
- https://access.redhat.com/security/cve/cve-2023-47211
- https://www.nsfocus.net/vulndb/92336
- https://avd.aliyun.com/product?prod=manageengine_opmanager
