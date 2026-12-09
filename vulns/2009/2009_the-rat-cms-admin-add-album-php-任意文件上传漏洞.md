---
title: The Rat CMS 'admin/add_album.php'任意文件上传漏洞
cve: ''
severity: 中危
type: 其他
vendor: ''
product: The Rat CMS
published: '2009-09-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/p31mzyGmG7mbeUJScNmpYyjbskaGyepnG7xNWZ4L0gA92KT_s9Y-nDYF3U9yLQlKkhK_hhaAgBDhfMxu3p4OEu16j8GLsfzpZDH-YVl_6g9UXexJ
references:
- https://exchange.xforce.ibmcloud.com/vulnerabilities/53087
- https://www.exploit-db.com/exploits/9599
- https://nvd.nist.gov/vuln/detail/CVE-2009-3173
- https://devhub.checkmarx.com/cve-details/cve-2009-3173/
- https://www.threatquarters.com/cves/CVE-2009-3173
---

# The Rat CMS 'admin/add_album.php'任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/p31mzyGmG7mbeUJScNmpYyjbskaGyepnG7xNWZ4L0gA92KT_s9Y-nDYF3U9yLQlKkhK_hhaAgBDhfMxu3p4OEu16j8GLsfzpZDH-YVl_6g9UXexJ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：The Rat CMS
- **收录日期**：2009-09-12
- **PoC 状态**：Not yet public

## 描述

Rat CMS Alpha 2版本的admin/add_album.php中存在无限制文件上传漏洞。远程攻击者通过上传一个具有可执行扩展名的文件，并通过对images/的文件的一个直接请求来对其进行访问，以执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://exchange.xforce.ibmcloud.com/vulnerabilities/53087
- https://www.exploit-db.com/exploits/9599
- https://nvd.nist.gov/vuln/detail/CVE-2009-3173
- https://devhub.checkmarx.com/cve-details/cve-2009-3173/
- https://www.threatquarters.com/cves/CVE-2009-3173
