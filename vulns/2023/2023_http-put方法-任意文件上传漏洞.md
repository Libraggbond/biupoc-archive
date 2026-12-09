---
title: HTTP PUT方法 任意文件上传漏洞
cve: ''
severity: 高危
type: 文件上传
vendor: ''
product: HTTP
published: '2023-07-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FaWcseatiOgGL3t7AmIENcl2B2XQmmpLQaAHd-1aaSSnkgjodyMuENh5ysQ8BxXDu-V_M3365c2mg2KZ_ro32uE3
references:
- https://www.cnblogs.com/lijingrong/p/13672092.html
- https://ask.csdn.net/questions/9067471
- https://ninjia.gitbook.io/secskill/web/file
- https://tatsumaki.cn/2020/06/07/sort-algorithms/
- https://www.javasec.org/java-vuls/FileUpload.html
- https://zhuanlan.zhihu.com/p/41454441
- http://joker-vip.github.io/2022/03/07/%E9%80%9A%E8%BF%87%20PUT%20%E6%96%B9%E6%B3%95%E7%9A%84%20Tomcat%20%E4%BB%BB%E6%84%8F%E5%86%99%E5%85%A5%E6%96%87%E4%BB%B6%E6%BC%8F%E6%B4%9E%20(CVE-2017-12615)/
- https://medium.com/@sohailahmed0x0/http-put-method-enabled-leading-to-file-upload-9199661d59da
- https://www.acunetix.com/vulnerabilities/web/file-creation-via-http-method-put/
- https://infosecwriteups.com/critical-vulnerability-file-upload-to-rce-via-put-method-on-clientapp-cbbd4dc70b33
- https://www.cobalt.io/vulnerability-wiki/v14-config/put-method-allows-malicious-file-upload
- https://portswigger.net/kb/issues/00100900_http-put-method-is-enabled
- https://www.tenable.com/plugins/nessus/105006
- https://www.vaadata.com/en/blog/file-upload-vulnerabilities-and-security-best-practices/
- https://www.smeegesec.com/2014/10/detecting-and-exploiting-http-put-method.html
---

# HTTP PUT方法 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FaWcseatiOgGL3t7AmIENcl2B2XQmmpLQaAHd-1aaSSnkgjodyMuENh5ysQ8BxXDu-V_M3365c2mg2KZ_ro32uE3) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件上传
- **影响产品**：HTTP
- **收录日期**：2023-07-05
- **PoC 状态**：Not yet public

## 描述

PUT方法是HTTP协议中的一种请求方法，通常用于向服务器上传文件或创建新资源。然而，如果服务器没有正确验证或限制对PUT方法的访问权限，攻击者可以构造恶意的PUT请求，将恶意文件上传到服务器上，进而执行任意代码或者破坏目标系统的完整性。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/lijingrong/p/13672092.html
- https://ask.csdn.net/questions/9067471
- https://ninjia.gitbook.io/secskill/web/file
- https://tatsumaki.cn/2020/06/07/sort-algorithms/
- https://www.javasec.org/java-vuls/FileUpload.html
- https://zhuanlan.zhihu.com/p/41454441
- http://joker-vip.github.io/2022/03/07/%E9%80%9A%E8%BF%87%20PUT%20%E6%96%B9%E6%B3%95%E7%9A%84%20Tomcat%20%E4%BB%BB%E6%84%8F%E5%86%99%E5%85%A5%E6%96%87%E4%BB%B6%E6%BC%8F%E6%B4%9E%20(CVE-2017-12615)/
- https://medium.com/@sohailahmed0x0/http-put-method-enabled-leading-to-file-upload-9199661d59da
- https://www.acunetix.com/vulnerabilities/web/file-creation-via-http-method-put/
- https://infosecwriteups.com/critical-vulnerability-file-upload-to-rce-via-put-method-on-clientapp-cbbd4dc70b33
- https://www.cobalt.io/vulnerability-wiki/v14-config/put-method-allows-malicious-file-upload
- https://portswigger.net/kb/issues/00100900_http-put-method-is-enabled
- https://www.tenable.com/plugins/nessus/105006
- https://www.vaadata.com/en/blog/file-upload-vulnerabilities-and-security-best-practices/
- https://www.smeegesec.com/2014/10/detecting-and-exploiting-http-put-method.html
