---
title: LG LED remove3DLUT 任意文件删除漏洞
cve: ''
severity: 中危
type: Dir-traversal
vendor: ''
product: LG LED
published: '2024-08-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/UCas05bdf-hes3HBuxu8fKnGx70k4Z8Mwe3Iny9Dh-T7OBZ1qxi_idWwnoC4mz4XPQk_jAnfgRO3wXFLCczKJn-qqnxsoA
references:
- https://www.tenable.com/security/research/tra-2023-38
- https://success.trendmicro.com/en-US/solution/KA-0016130
- https://docs.sophos.com/releasenotes/output/en-us/nsg/IPSReleaseNotes/7.21.98_s.pdf
- https://autoupdate.ngfw.forcepoint.com/download/dynup/sgpkg-1983-SUMMARY.html
- https://cve.akaoma.com/vendor/lg
- https://app.opencve.io/cve/?vendor=lg&page=2
- https://www.cvedetails.com/cve/CVE-2023-4615/
---

# LG LED remove3DLUT 任意文件删除漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UCas05bdf-hes3HBuxu8fKnGx70k4Z8Mwe3Iny9Dh-T7OBZ1qxi_idWwnoC4mz4XPQk_jAnfgRO3wXFLCczKJn-qqnxsoA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Dir-traversal
- **影响产品**：LG LED
- **收录日期**：2024-08-14
- **PoC 状态**：Not yet public

## 描述

LG LED Assistant 是设置 LG LED灯光最简单、最方便的软件。LG LED remove3DLUT存在任意文件删除漏洞，此漏洞是由于remove3DLUT对请求中的参数数据验证不足导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.tenable.com/security/research/tra-2023-38
- https://success.trendmicro.com/en-US/solution/KA-0016130
- https://docs.sophos.com/releasenotes/output/en-us/nsg/IPSReleaseNotes/7.21.98_s.pdf
- https://autoupdate.ngfw.forcepoint.com/download/dynup/sgpkg-1983-SUMMARY.html
- https://cve.akaoma.com/vendor/lg
- https://app.opencve.io/cve/?vendor=lg&page=2
- https://www.cvedetails.com/cve/CVE-2023-4615/
