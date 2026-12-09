---
title: Magento Community Edition MAGMI插件任意文件上传漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: ''
product: Magento
published: '2014-11-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/N_DECGL7nH-D7ndMnjxE8hA8_RBjajthr0EofNQHI7JWo3jyUCurIj_8w-ID3uPUduS38JKvBMDv7KC9i9neFxVt0YaCHOe4a7MqNbGJu-39ROMadQ
references:
- https://nvd.nist.gov/vuln/detail/CVE-2014-8770
- https://github.com/advisories/GHSA-x3gh-95p8-43qv
- https://www.exploit-db.com/exploits/35052
- https://cve.imfht.com/detail/CVE-2014-8770
- https://www.anquanke.com/post/id/82721
- https://securityaffairs.com/107801/hacking/magmi-magento-plugin-flaws.html
- https://pentest-tools.com/vulnerabilities-exploits/magmi-magento-mass-importer-0717a-unrestricted-file-upload-vulnerability_10895
- https://www.tenable.com/blog/cve-2020-5776-cve-2020-5777-multiple-vulnerabilities-in-the-magmi-magento-mass-import-plugin
---

# Magento Community Edition MAGMI插件任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/N_DECGL7nH-D7ndMnjxE8hA8_RBjajthr0EofNQHI7JWo3jyUCurIj_8w-ID3uPUduS38JKvBMDv7KC9i9neFxVt0YaCHOe4a7MqNbGJu-39ROMadQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：Magento
- **收录日期**：2014-11-14
- **PoC 状态**：Not yet public

## 描述

Magento是美国Magento公司的一套开源的PHP电子商务系统，它提供权限管理、搜索引擎和支付网关等功能。Magento Community Edition（CE）是一个社区版。MAGMI（又名Magento Mass Importer）是其中的一个用于将大量的产品目录导入到Magento系统中的插件。 Magento CE MAGMI插件0.7.17a及之前版本的magmi/web/magmi.php脚本中存在任意文件上传漏洞。远程攻击者可借助ZIP文件中特制的PHP文件利用该漏洞执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2014-8770
- https://github.com/advisories/GHSA-x3gh-95p8-43qv
- https://www.exploit-db.com/exploits/35052
- https://cve.imfht.com/detail/CVE-2014-8770
- https://www.anquanke.com/post/id/82721
- https://securityaffairs.com/107801/hacking/magmi-magento-plugin-flaws.html
- https://pentest-tools.com/vulnerabilities-exploits/magmi-magento-mass-importer-0717a-unrestricted-file-upload-vulnerability_10895
- https://www.tenable.com/blog/cve-2020-5776-cve-2020-5777-multiple-vulnerabilities-in-the-magmi-magento-mass-import-plugin
