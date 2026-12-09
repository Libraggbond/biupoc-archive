---
title: D-Link 多设备 gena.cgi 栈溢出漏洞
cve: ''
severity: 高危
type: Overflow
vendor: d-link
product: D-Link
published: '2024-05-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TUMENLpPymGkv47zIUvLqnHzoZDg8cNPa3k0-IoEd5knIk748P4_LRWxp_bxzoo3bmBH3vItFjtN9aCW-fiozulLppQ
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-28797
- https://nvd.nist.gov/vuln/detail/CVE-2025-13189
- https://www.cve.org/CVERecord?id=CVE-2025-13189
- https://supportannouncement.us.dlink.com/security/publication.aspx?name=SAP10300
- https://vuldb.com/submit/685540
- https://cert.kenet.or.ke/cve-2025-13189-d-link-dir-816l-genacgi-genacgimain-stack-based-overflow
- https://github.com/advisories/GHSA-27q7-wp8x-jjqq
- https://vulners.com/cve/CVE-2025-13189
- https://www.facebook.com/groups/494596534740263/posts/1896049231261646/
- https://app.opencve.io/cve/?product=dir-816&vendor=dlink
- https://feedly.com/cve/vendors/dlink?page=5
---

# D-Link 多设备 gena.cgi 栈溢出漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TUMENLpPymGkv47zIUvLqnHzoZDg8cNPa3k0-IoEd5knIk748P4_LRWxp_bxzoo3bmBH3vItFjtN9aCW-fiozulLppQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Overflow
- **影响产品**：D-Link
- **收录日期**：2024-05-09
- **PoC 状态**：Not yet public

## 描述

D-Link Go-RT-AC750 GORTAC750_A1_FW_v101b03和DIR 645A1 1.06B01_Beta01存在栈溢出漏洞，该漏洞是由于gena.cgi接口对用户的请求验证不当。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2025-28797
- https://nvd.nist.gov/vuln/detail/CVE-2025-13189
- https://www.cve.org/CVERecord?id=CVE-2025-13189
- https://supportannouncement.us.dlink.com/security/publication.aspx?name=SAP10300
- https://vuldb.com/submit/685540
- https://cert.kenet.or.ke/cve-2025-13189-d-link-dir-816l-genacgi-genacgimain-stack-based-overflow
- https://github.com/advisories/GHSA-27q7-wp8x-jjqq
- https://vulners.com/cve/CVE-2025-13189
- https://www.facebook.com/groups/494596534740263/posts/1896049231261646/
- https://app.opencve.io/cve/?product=dir-816&vendor=dlink
- https://feedly.com/cve/vendors/dlink?page=5
