---
title: OpenX banner-edit.php脚本任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: OpenX
published: '2009-11-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6Rk3F6CaQ7oJYqxJD7cpKSgPeEjwuQfnwxAvGcJN_-C8Th-Z-MDeXA_ylH3k6xqgaV-rctJrH-CduoUxV9-EaLhRW7AVSuXbcr1mKyox
references:
- https://www.rapid7.com/db/modules/exploit/unix/webapp/openx_banner_edit/
- https://nvd.nist.gov/vuln/detail/CVE-2009-4098
- https://www.invicti.com/web-application-vulnerabilities/openx-arbitrary-file-upload
- https://www.tenable.com/plugins/nnm/5246
- https://qkl.seebug.org/vuldb/ssvid-14988
- https://www.cve.org/CVERecord?id=CVE-2009-4098
- https://security-tracker.debian.org/tracker/CVE-2009-4098
---

# OpenX banner-edit.php脚本任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6Rk3F6CaQ7oJYqxJD7cpKSgPeEjwuQfnwxAvGcJN_-C8Th-Z-MDeXA_ylH3k6xqgaV-rctJrH-CduoUxV9-EaLhRW7AVSuXbcr1mKyox) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：OpenX
- **收录日期**：2009-11-29
- **PoC 状态**：Not yet public

## 描述

OpenX是用PHP编写的开源广告服务器。 OpenX的banner-edit.php脚本允许向webroot中的文件夹上传带有任意扩展名的文件，通过上传包含有GIF标记串的特制PHP脚本就可以导致执行任意PHP代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.rapid7.com/db/modules/exploit/unix/webapp/openx_banner_edit/
- https://nvd.nist.gov/vuln/detail/CVE-2009-4098
- https://www.invicti.com/web-application-vulnerabilities/openx-arbitrary-file-upload
- https://www.tenable.com/plugins/nnm/5246
- https://qkl.seebug.org/vuldb/ssvid-14988
- https://www.cve.org/CVERecord?id=CVE-2009-4098
- https://security-tracker.debian.org/tracker/CVE-2009-4098
