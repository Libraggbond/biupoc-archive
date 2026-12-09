---
title: Dotclear Media Manager updateFile函数任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: Dotclear Media Manager
published: '2011-06-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-lmpBSfgX2-0eIHyvPg6A6HBE4c-y4BvRVKV8XSmHsmUU2vrnGTHn8IzcHp498BKYZeQwjSjSwd2qZk_u1ylkACvA5QuHtiGBPz4lLzUej7GLOPEJf7iDDsH
references:
- https://nvd.nist.gov/vuln/detail/CVE-2011-1584
- https://www.cvedetails.com/cve/CVE-2011-1584/
- https://access.redhat.com/security/cve/cve-2011-1584
- https://www.cve.org/CVERecord?id=CVE-2011-1584
- https://pentest-tools.com/vulnerabilities-exploits/dotclear-arbitrary-file-upload-vulnerability_16513
- http://jvndb.jvn.jp/ja/contents/2011/JVNDB-2011-004454.html
- https://karmainsecurity.com/KIS-2014-06
- https://seclists.org/fulldisclosure/2014/May/122
---

# Dotclear Media Manager updateFile函数任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-lmpBSfgX2-0eIHyvPg6A6HBE4c-y4BvRVKV8XSmHsmUU2vrnGTHn8IzcHp498BKYZeQwjSjSwd2qZk_u1ylkACvA5QuHtiGBPz4lLzUej7GLOPEJf7iDDsH) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Dotclear Media Manager
- **收录日期**：2011-06-08
- **PoC 状态**：Not yet public

## 描述

Dotclear是软件开发者Olivier Meunier所研发的一套免费的基于PHP和MySQL的博客（Blog）发布软件。 Dotclear 2.2.3之前版本中存在任意文件上传漏洞。该漏洞源于的Media Manager的inc/core/class.dc.media.php中的updateFile函数没有正确验证所上传文件的类型，远程认证用户可以借助media_path或media_file参数上传任意文件并执行任意PHP代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2011-1584
- https://www.cvedetails.com/cve/CVE-2011-1584/
- https://access.redhat.com/security/cve/cve-2011-1584
- https://www.cve.org/CVERecord?id=CVE-2011-1584
- https://pentest-tools.com/vulnerabilities-exploits/dotclear-arbitrary-file-upload-vulnerability_16513
- http://jvndb.jvn.jp/ja/contents/2011/JVNDB-2011-004454.html
- https://karmainsecurity.com/KIS-2014-06
- https://seclists.org/fulldisclosure/2014/May/122
