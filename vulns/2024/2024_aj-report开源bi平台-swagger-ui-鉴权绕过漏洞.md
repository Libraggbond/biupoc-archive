---
title: AJ-Report开源BI平台 swagger-ui 鉴权绕过漏洞
cve: ''
severity: 高危
type: Other
vendor: anji-plus
product: AJ-Report
published: '2024-05-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/d4op8VpTFPXEPr50oBSwJZnZrXylGEdtizZhm7b0kuokLqs-mBUTMg3MGzMS5Xcp_qZC5p3p9NgTpxQbSDbkgYP-afYDXmfAU7RHEsRV-nI
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/AJ-Report-%E8%AE%A4%E8%AF%81%E7%BB%95%E8%BF%87%E4%B8%8E%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CNVD-2024-15077.md
- https://www.cnblogs.com/Rainy-Day/p/18220776
- https://cloud.tencent.com/developer/article/2419692
- https://avd.aliyun.com/detail?id=AVD-2024-7314
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-15077
- https://github.com/vulhub/vulhub/blob/master/aj-report/CNVD-2024-15077/README.md
- https://github.com/advisories/GHSA-29j3-7mhp-wmwm
- https://www.vulncheck.com/advisories/aj-report-swagger
---

# AJ-Report开源BI平台 swagger-ui 鉴权绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/d4op8VpTFPXEPr50oBSwJZnZrXylGEdtizZhm7b0kuokLqs-mBUTMg3MGzMS5Xcp_qZC5p3p9NgTpxQbSDbkgYP-afYDXmfAU7RHEsRV-nI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Other
- **影响产品**：AJ-Report
- **收录日期**：2024-05-31
- **PoC 状态**：Not yet public

## 描述

AJ-Report开源BI平台存在鉴权绕过漏洞，此漏洞是由于 validation 接口未充分验证用户的身份所导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/AJ-Report-%E8%AE%A4%E8%AF%81%E7%BB%95%E8%BF%87%E4%B8%8E%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CNVD-2024-15077.md
- https://www.cnblogs.com/Rainy-Day/p/18220776
- https://cloud.tencent.com/developer/article/2419692
- https://avd.aliyun.com/detail?id=AVD-2024-7314
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-15077
- https://github.com/vulhub/vulhub/blob/master/aj-report/CNVD-2024-15077/README.md
- https://github.com/advisories/GHSA-29j3-7mhp-wmwm
- https://www.vulncheck.com/advisories/aj-report-swagger
