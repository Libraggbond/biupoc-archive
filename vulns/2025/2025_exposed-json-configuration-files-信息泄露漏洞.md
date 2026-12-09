---
title: Exposed JSON Configuration Files 信息泄露漏洞
cve: ''
severity: 高危
type: 信息泄露
vendor: ''
product: Exposed JSON Configuration Files
published: '2025-07-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/sMDS4sxdF64Zf0ZPm7x_CxUe0j108uJO30e-8W3enkxcfNqhDdAqDm4LoSj_dSQ9UiFwuv0NuwuV_dE-D_sTF08fuCDTuhPnbNQFNlvy
references:
- https://docs.escape.tech/documentation/reference/vulnerabilities/config_json_exposure_fuzz/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/config-json-exposure-fuzz.yaml
- https://www.acunetix.com/vulnerabilities/web/unprotected-json-file-leaking-secrets/
- https://cve.imfht.com/poc_detail/754e7164b43362152721de00d58b2caac30b8204
- https://medium.com/@m.habibgpi/critical-misconfiguration-unprotected-config-json-1a867d5d89e2
- https://www.akto.io/test/config-file-exposure
- https://osintteam.blog/json-responsedisclosure-from-recon-to-advanced-detection-3413df37461c
- https://hackerone.com/reports/3382796
- https://groups.google.com/g/dspace-tech/c/uuaEONDXytM
---

# Exposed JSON Configuration Files 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sMDS4sxdF64Zf0ZPm7x_CxUe0j108uJO30e-8W3enkxcfNqhDdAqDm4LoSj_dSQ9UiFwuv0NuwuV_dE-D_sTF08fuCDTuhPnbNQFNlvy) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄露
- **影响产品**：Exposed JSON Configuration Files
- **收录日期**：2025-07-29
- **PoC 状态**：Not yet public

## 描述

该漏洞检测暴露的 JSON 配置文件，这些文件可能包含敏感信息，包括 API 密钥、访问令牌、AWS 凭据、数据库配置、基础 URL、文件路径和应用程序设置。这些文件通常包含生产配置和凭据，不应公开访问。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://docs.escape.tech/documentation/reference/vulnerabilities/config_json_exposure_fuzz/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/config-json-exposure-fuzz.yaml
- https://www.acunetix.com/vulnerabilities/web/unprotected-json-file-leaking-secrets/
- https://cve.imfht.com/poc_detail/754e7164b43362152721de00d58b2caac30b8204
- https://medium.com/@m.habibgpi/critical-misconfiguration-unprotected-config-json-1a867d5d89e2
- https://www.akto.io/test/config-file-exposure
- https://osintteam.blog/json-responsedisclosure-from-recon-to-advanced-detection-3413df37461c
- https://hackerone.com/reports/3382796
- https://groups.google.com/g/dspace-tech/c/uuaEONDXytM
