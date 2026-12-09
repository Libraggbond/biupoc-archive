---
title: Kalptaru_Infotech Star Articles 'user.modify.profile.php' 任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: Kalptaru Infotech
published: '2009-08-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Nucr7ed9-XxpfRRftWfJGWwnylJ5nWlwFJLOaT4T7iNlIX7UYl8zzubxhM_qWwnQGx_gYUTajr_Hh1U66Xv6bgKV3MlweTYYempPKSB1wCJOCx0KGfuYu2FBfOKxC5igInklp_mZxe2Of2M
references:
- https://nvd.nist.gov/vuln/detail/CVE-2008-7076
- https://www.cve.org/CVERecord?id=CVE-2008-7076
- https://vulnerability.circl.lu/search?vendor=kalptaru_infotech&product=stararticles
- https://exchange.xforce.ibmcloud.com/vulnerabilities/46982
- https://www.exploit-db.com/exploits/7251
- https://cve.imfht.com/detail/CVE-2008-7076?lang=en
---

# Kalptaru_Infotech Star Articles 'user.modify.profile.php' 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Nucr7ed9-XxpfRRftWfJGWwnylJ5nWlwFJLOaT4T7iNlIX7UYl8zzubxhM_qWwnQGx_gYUTajr_Hh1U66Xv6bgKV3MlweTYYempPKSB1wCJOCx0KGfuYu2FBfOKxC5igInklp_mZxe2Of2M) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Kalptaru Infotech
- **收录日期**：2009-08-25
- **PoC 状态**：Not yet public

## 描述

Kalptaru Infotech Ltd. Star Articles 6.0版本中的user.modify.profile.php存在未限制文件上传漏洞。远程认证用户可以通过先上传一个带有可执行性扩展名的文件作为剖面照片，然后再借助一个对authorphoto/中的文件的直接请求来访问它，从而实现任意代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2008-7076
- https://www.cve.org/CVERecord?id=CVE-2008-7076
- https://vulnerability.circl.lu/search?vendor=kalptaru_infotech&product=stararticles
- https://exchange.xforce.ibmcloud.com/vulnerabilities/46982
- https://www.exploit-db.com/exploits/7251
- https://cve.imfht.com/detail/CVE-2008-7076?lang=en
