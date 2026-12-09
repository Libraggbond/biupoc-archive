---
title: Joomla! ‘JCE’ 组件任意文件上传漏洞
cve: ''
severity: 中危
type: 其他
vendor: joomla
product: Joomla
published: '2012-05-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uce0w51525931vnqqfBQ2Zug1VgVxLCXWwPolTPHroI8DSFz5wCBKxba8tFXhtXu6VX0flzPkb1OkYc6sblY5TrxT68Ewvxo
references:
- https://www.acunetix.com/vulnerabilities/web/joomla-jce-arbitrary-file-upload/
- https://nvd.nist.gov/vuln/detail/CVE-2011-5134
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:PHP:JOOMLA-JCE-FILE-UPLOAD.html
- https://www.rapid7.com/db/modules/exploit/unix/webapp/joomla_comjce_imgmanager/
- https://nvd.nist.gov/vuln/detail/CVE-2015-7339
- https://labs.integrity.pt/advisories/cve-2015-7339/
- https://zone.ci/aliyun/ali_nvd/207400.html
- https://github.com/advisories/GHSA-gmf4-rxmx-v3cp
- https://www.cvedetails.com/cve/CVE-2012-2902/
- https://www.exploit-db.com/exploits/17734
---

# Joomla! ‘JCE’ 组件任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uce0w51525931vnqqfBQ2Zug1VgVxLCXWwPolTPHroI8DSFz5wCBKxba8tFXhtXu6VX0flzPkb1OkYc6sblY5TrxT68Ewvxo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：Joomla
- **收录日期**：2012-05-22
- **PoC 状态**：Not yet public

## 描述

Joomla!是美国Open Source Matters团队的一套使用PHP和MySQL开发的开源、跨平台的内容管理系统(CMS)。Joomla!的Joomla Content Editor (JCE)组件2.1之前版本中的editor/extensions/browser/file.php中存在无限制文件上传漏洞。当组块被设置成大于0时，远程攻击者可通过上传一个有双倍延长的，如.jpg.pht的PHP文件，执行任意PHP代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.acunetix.com/vulnerabilities/web/joomla-jce-arbitrary-file-upload/
- https://nvd.nist.gov/vuln/detail/CVE-2011-5134
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:PHP:JOOMLA-JCE-FILE-UPLOAD.html
- https://www.rapid7.com/db/modules/exploit/unix/webapp/joomla_comjce_imgmanager/
- https://nvd.nist.gov/vuln/detail/CVE-2015-7339
- https://labs.integrity.pt/advisories/cve-2015-7339/
- https://zone.ci/aliyun/ali_nvd/207400.html
- https://github.com/advisories/GHSA-gmf4-rxmx-v3cp
- https://www.cvedetails.com/cve/CVE-2012-2902/
- https://www.exploit-db.com/exploits/17734
