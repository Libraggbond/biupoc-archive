---
title: Joomla! ‘media.php’任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: joomla
product: Joomla
published: '2013-10-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nv10ZGcTy4l9fuX7dgDDq711CcUoY1zrvECeq9FzKwpKqqQgHD5zlLDUPDjMV3qxtdDpmr0WJY0W1F5elotfL5dCcI73EpLzflU
references:
- https://www.tenablecloud.cn/plugins/was/114665
- https://www.netentsec.com/support/show-loopholeupgrade-1266.html
- https://www.hkcert.org/tc/security-bulletin/joomla-arbitrary-file-upload-vulnerability
- https://www.tenablecloud.cn/plugins/nessus/69273
- https://www.kb.cert.org/vuls/id/639620
- https://www.exploit-db.com/exploits/27610
- https://www.hkcert.org/my_url/en/alert/13080502
- https://nvd.nist.gov/vuln/detail/CVE-2013-5576
- https://developer.joomla.org/security-centre/961-20250301-core-malicious-file-uploads-via-media-manager.html
- https://www.rapid7.com/db/modules/exploit/unix/webapp/joomla_media_upload_exec/
---

# Joomla! ‘media.php’任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nv10ZGcTy4l9fuX7dgDDq711CcUoY1zrvECeq9FzKwpKqqQgHD5zlLDUPDjMV3qxtdDpmr0WJY0W1F5elotfL5dCcI73EpLzflU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Joomla
- **收录日期**：2013-10-09
- **PoC 状态**：Not yet public

## 描述

Joomla!是美国Open Source Matters团队的一套使用PHP和MySQL开发的开源、跨平台的内容管理系统(CMS)。 Joomla! 2.5.14之前的2.5.x版本和3.1.5之前的3.x版本中的媒体管理器中的administrator/components/com_media/helpers/media.php文件中存在安全漏洞。远程经过授权的用户或远程攻击者可借助尾部以‘.’命名的文件名，利用该漏洞绕过既定的访问限制，上传带有恶意扩展的文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.tenablecloud.cn/plugins/was/114665
- https://www.netentsec.com/support/show-loopholeupgrade-1266.html
- https://www.hkcert.org/tc/security-bulletin/joomla-arbitrary-file-upload-vulnerability
- https://www.tenablecloud.cn/plugins/nessus/69273
- https://www.kb.cert.org/vuls/id/639620
- https://www.exploit-db.com/exploits/27610
- https://www.hkcert.org/my_url/en/alert/13080502
- https://nvd.nist.gov/vuln/detail/CVE-2013-5576
- https://developer.joomla.org/security-centre/961-20250301-core-malicious-file-uploads-via-media-manager.html
- https://www.rapid7.com/db/modules/exploit/unix/webapp/joomla_media_upload_exec/
