---
title: PHPStudy 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: php
product: PHP
published: '2024-12-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xELwd_tYQbAr4ksqpUmR2Z3iPB2Tv_rTGZ93oO0ovLZ26EraDMuwk1_rOD_jqteYyN1NEFiZVXZnlD51
references:
- https://github.com/theLSA/phpstudy-backdoor-rce
- https://cloud.tencent.com/developer/article/1525247
- https://www.cnblogs.com/yuzly/p/11610061.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-34061
- https://www.sentinelone.com/vulnerability-database/cve-2025-34061/
- https://www.rapid7.com/db/modules/exploit/multi/http/phpstudy_backdoor_rce/
- https://cloud.baidu.com/article/3315354
- https://pingmaoer.github.io/2019/09/24/phpstudy%E5%90%8E%E9%97%A8RCE%E5%A4%8D%E7%8E%B0/
- https://www.exploit-db.com/exploits/48192
- https://forum.90sec.com/t/topic/504
---

# PHPStudy 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xELwd_tYQbAr4ksqpUmR2Z3iPB2Tv_rTGZ93oO0ovLZ26EraDMuwk1_rOD_jqteYyN1NEFiZVXZnlD51) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：PHP
- **收录日期**：2024-12-27
- **PoC 状态**：Not yet public

## 描述

远程代码执行漏洞是指攻击者通过某些漏洞在服务器上执行任意代码，这通常是由于应用程序对外部输入的验证不足或处理不当造成的。攻击者可以利用这个漏洞上传恶意代码或直接通过HTTP请求发送恶意代码，从而控制服务器，进行包括数据窃取、网站篡改、服务器资源滥用等在内的多种恶意行为。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/theLSA/phpstudy-backdoor-rce
- https://cloud.tencent.com/developer/article/1525247
- https://www.cnblogs.com/yuzly/p/11610061.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-34061
- https://www.sentinelone.com/vulnerability-database/cve-2025-34061/
- https://www.rapid7.com/db/modules/exploit/multi/http/phpstudy_backdoor_rce/
- https://cloud.baidu.com/article/3315354
- https://pingmaoer.github.io/2019/09/24/phpstudy%E5%90%8E%E9%97%A8RCE%E5%A4%8D%E7%8E%B0/
- https://www.exploit-db.com/exploits/48192
- https://forum.90sec.com/t/topic/504
