---
title: Foxit Studio Photo PSD文件处理越界写漏洞
cve: ''
severity: 中危
type: Code-execution
vendor: ''
product: Foxit Studio
published: '2024-04-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XMl5j-VYQSALMwGtwxcfFM6IQ71ql0HXBX-Q8N8oLj_wY2_MJfnk9zdHlae29jEYJxVnXPmWuD218Ad-6W0Wl-Q3Qvt_6DrRK8g
references:
- https://www.tenablecloud.cn/plugins/nessus/139924
- https://www.nsfocus.net/vulndb/52963
- https://www.foxit.com/support/security-bulletins.html
- https://www.cnvd.org.cn/patchInfo/show/159439
- https://idocdown.com/app/articles/blogs/detail/6452
- https://www.fortiguard.com/encyclopedia/ips/48869
- https://www.zerodayinitiative.com/advisories/ZDI-20-1079/
- https://www.keysight.com/us/en/strikes/exploits/clientside/cve_2020_8878_foxit_studio_photo_oob_write.xml
- https://nvd.nist.gov/vuln/detail/CVE-2020-17403
- https://cvepremium.circl.lu/vuln/cve-2020-17403
---

# Foxit Studio Photo PSD文件处理越界写漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XMl5j-VYQSALMwGtwxcfFM6IQ71ql0HXBX-Q8N8oLj_wY2_MJfnk9zdHlae29jEYJxVnXPmWuD218Ad-6W0Wl-Q3Qvt_6DrRK8g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Code-execution
- **影响产品**：Foxit Studio
- **收录日期**：2024-04-11
- **PoC 状态**：Not yet public

## 描述

Foxit Studio Photo中存在越界写漏洞。该漏洞是由于应用对PSD文件处理不当导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.tenablecloud.cn/plugins/nessus/139924
- https://www.nsfocus.net/vulndb/52963
- https://www.foxit.com/support/security-bulletins.html
- https://www.cnvd.org.cn/patchInfo/show/159439
- https://idocdown.com/app/articles/blogs/detail/6452
- https://www.fortiguard.com/encyclopedia/ips/48869
- https://www.zerodayinitiative.com/advisories/ZDI-20-1079/
- https://www.keysight.com/us/en/strikes/exploits/clientside/cve_2020_8878_foxit_studio_photo_oob_write.xml
- https://nvd.nist.gov/vuln/detail/CVE-2020-17403
- https://cvepremium.circl.lu/vuln/cve-2020-17403
