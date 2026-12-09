---
title: Joomla! JCE组件任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: joomla
product: Joomla
published: '2012-08-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4D91W6kQCR8S0vLCqDjKncEWYQQVyKfOz83sL40jUulGEVswFAB06TWQL-s8dmEo5o3t6MpnnK4Tfl4pzsIZAS4
references:
- https://zone.ci/aliyun/ali_nvd/207400.html
- https://www.acunetix.com/vulnerabilities/web/joomla-jce-arbitrary-file-upload/
- https://nvd.nist.gov/vuln/detail/CVE-2011-5134
- https://nvd.nist.gov/vuln/detail/CVE-2015-7339
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:PHP:JOOMLA-JCE-FILE-UPLOAD.html
- https://www.rapid7.com/db/modules/exploit/unix/webapp/joomla_comjce_imgmanager/
- https://labs.integrity.pt/advisories/cve-2015-7339/
- https://github.com/advisories/GHSA-gmf4-rxmx-v3cp
- https://www.cvedetails.com/cve/CVE-2012-2902/
- https://www.joomlacontenteditor.net/
---

# Joomla! JCE组件任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4D91W6kQCR8S0vLCqDjKncEWYQQVyKfOz83sL40jUulGEVswFAB06TWQL-s8dmEo5o3t6MpnnK4Tfl4pzsIZAS4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Joomla
- **收录日期**：2012-08-31
- **PoC 状态**：Not yet public

## 描述

Joomla!是美国Open Source Matters团队的一套使用PHP和MySQL开发的开源、跨平台的内容管理系统(CMS)。 Joomla!中的JCE组件2.0.18之前版本中的editor/extensions/browser/file.php中存在未限制任意文件上传漏洞。远程攻击者可利用该漏洞通过上传一个双扩展名的文件如.php.gif，执行任意PHP代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zone.ci/aliyun/ali_nvd/207400.html
- https://www.acunetix.com/vulnerabilities/web/joomla-jce-arbitrary-file-upload/
- https://nvd.nist.gov/vuln/detail/CVE-2011-5134
- https://nvd.nist.gov/vuln/detail/CVE-2015-7339
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:PHP:JOOMLA-JCE-FILE-UPLOAD.html
- https://www.rapid7.com/db/modules/exploit/unix/webapp/joomla_comjce_imgmanager/
- https://labs.integrity.pt/advisories/cve-2015-7339/
- https://github.com/advisories/GHSA-gmf4-rxmx-v3cp
- https://www.cvedetails.com/cve/CVE-2012-2902/
- https://www.joomlacontenteditor.net/
