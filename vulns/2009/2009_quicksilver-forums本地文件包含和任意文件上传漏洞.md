---
title: Quicksilver Forums本地文件包含和任意文件上传漏洞
cve: ''
severity: 中危
type: 路径遍历
vendor: ''
product: Quicksilver Forums
published: '2009-08-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Rt1rRNx2zjk6FEPDGCIZG50soB9fnCPsn8wFlGciq-Yl_bumFq6v1-Z__9Xpnu1qGmu6nmWxsdifz2er3phJA3eFARyxWS6E82FjI5iibN8YejLX5_4
references:
- https://pentest-tools.com/vulnerabilities-exploits/quicksilver-forums-local-file-include-and-arbitrary-file-upload-vulnerabilities_18395
- https://exchange.xforce.ibmcloud.com/vulnerabilities/46823
- https://nvd.nist.gov/vuln/detail/CVE-2008-7064
- https://www.exploit-db.com/exploits/7217
- https://www.cve.org/CVERecord?id=CVE-2008-7064
- https://www.cvedetails.com/version-list/3604/6300/1/Quicksilver-Forums-Quicksilver-Forums.html
---

# Quicksilver Forums本地文件包含和任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Rt1rRNx2zjk6FEPDGCIZG50soB9fnCPsn8wFlGciq-Yl_bumFq6v1-Z__9Xpnu1qGmu6nmWxsdifz2er3phJA3eFARyxWS6E82FjI5iibN8YejLX5_4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：路径遍历
- **影响产品**：Quicksilver Forums
- **收录日期**：2009-08-25
- **PoC 状态**：Not yet public

## 描述

当在Windows上运行时，在QSF Portal 1.4.5之前版本中使用的Quicksilver Forums 1.4.2及之前版本中的global.php的get_lang函数中存在目录遍历漏洞。远程攻击者可以借助到index.php的lang参数中的“\”，包含并执行任意本地文件，这会绕过保护机制，因为该保护机制只验证“/”。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://pentest-tools.com/vulnerabilities-exploits/quicksilver-forums-local-file-include-and-arbitrary-file-upload-vulnerabilities_18395
- https://exchange.xforce.ibmcloud.com/vulnerabilities/46823
- https://nvd.nist.gov/vuln/detail/CVE-2008-7064
- https://www.exploit-db.com/exploits/7217
- https://www.cve.org/CVERecord?id=CVE-2008-7064
- https://www.cvedetails.com/version-list/3604/6300/1/Quicksilver-Forums-Quicksilver-Forums.html
