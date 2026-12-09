---
title: WebXell Editor 'upload_pictures.php' 任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: WebXell Editor
published: '2008-07-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8RdMlSsWXkTq7X08hYn3en5mVj0SVDffJM1MpyVM73EWMX0avwhoo0iWNlv4EHwlpeQZcAcC7ItFFcHIIEVt2iCT2QfeVAu2cKRN7i9yZ-Xf3lUnFzH_4g
references:
- https://www.exploit-db.com/exploits/6015
- https://nvd.nist.gov/vuln/detail/CVE-2008-3178
- https://github.com/advisories/GHSA-fw2x-37cc-fvp5
- https://www.threatquarters.com/cves/CVE-2008-3178
- https://strobes.co/vi/cve/CVE-2008-3178/
---

# WebXell Editor 'upload_pictures.php' 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8RdMlSsWXkTq7X08hYn3en5mVj0SVDffJM1MpyVM73EWMX0avwhoo0iWNlv4EHwlpeQZcAcC7ItFFcHIIEVt2iCT2QfeVAu2cKRN7i9yZ-Xf3lUnFzH_4g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：WebXell Editor
- **收录日期**：2008-07-16
- **PoC 状态**：Not yet public

## 描述

WebXell Editor 是一款基于web电子表格软件。 WebXell Editor 0.1.3的upload_pictures.php中存在无限制文件上传漏洞，该漏洞会允许远程攻击者通过上传一个具有jpeg文件类型的.php文件并通过向upload/中的文件提交一个直接请求来对此进行访问，以执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/6015
- https://nvd.nist.gov/vuln/detail/CVE-2008-3178
- https://github.com/advisories/GHSA-fw2x-37cc-fvp5
- https://www.threatquarters.com/cves/CVE-2008-3178
- https://strobes.co/vi/cve/CVE-2008-3178/
