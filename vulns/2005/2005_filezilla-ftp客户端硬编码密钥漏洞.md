---
title: FileZilla FTP客户端硬编码密钥漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: FTP
published: '2005-09-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3AzBrFmBHLCbRWMnlnDPXF4I9qe1B5c65sL-ZqgkGPn5MaTMduKf892fU5yzA3RMxwt5gVKm7Ld0UzUcx1j7iWWuCDpcjQ
references:
- https://www.exploit-db.com/exploits/26220
- http://zone.ci/aliyun/ali_nvd/238759.html
- https://nvd.nist.gov/vuln/detail/CVE-2005-2898
- https://exchange.xforce.ibmcloud.com/vulnerabilities/22135
- https://trac.filezilla-project.org/ticket/5530
- https://www.bleepingcomputer.com/news/software/hacked-user-develops-filezilla-version-that-encrypts-ftp-passwords/
- https://forum.filezilla-project.org/viewtopic.php?t=24631
---

# FileZilla FTP客户端硬编码密钥漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3AzBrFmBHLCbRWMnlnDPXF4I9qe1B5c65sL-ZqgkGPn5MaTMduKf892fU5yzA3RMxwt5gVKm7Ld0UzUcx1j7iWWuCDpcjQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：FTP
- **收录日期**：2005-09-15
- **PoC 状态**：Not yet public

## 描述

FileZilla是一款Windows平台的开放源码FTP/SFTP客户端。 FileZilla将配置设置保存在XML文件或Windows注册表中，具体取决于安装时用户的偏好。但任何一种保存方式都是将除口令以外的配置设置以明文保存的，而口令是以很弱的XOR加密保存的，很容易恢复。XOR加密方法总是使用相同的硬编码加密密钥，任何人都可以分析应用程序的源码找到密钥。注意：这个漏洞厂商存在争议。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/26220
- http://zone.ci/aliyun/ali_nvd/238759.html
- https://nvd.nist.gov/vuln/detail/CVE-2005-2898
- https://exchange.xforce.ibmcloud.com/vulnerabilities/22135
- https://trac.filezilla-project.org/ticket/5530
- https://www.bleepingcomputer.com/news/software/hacked-user-develops-filezilla-version-that-encrypts-ftp-passwords/
- https://forum.filezilla-project.org/viewtopic.php?t=24631
