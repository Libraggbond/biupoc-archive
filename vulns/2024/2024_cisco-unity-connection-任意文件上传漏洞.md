---
title: Cisco Unity Connection 任意文件上传漏洞
cve: ''
severity: 高危
type: 文件上传
vendor: cisco
product: Cisco Unity Connection
published: '2024-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Z1vXiQKN6AjU4aTKFNsT_qfJTCZTfZLaDWZxHiQ3M6zm8BkJQ1PaFaQj8dj1fZuob6_c_K4QuYSEwYlaJrwQhAoLTOVHX-G6wHY
references:
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-cuc-unauth-afu-FROYsCsD
- https://www.tenablecloud.cn/plugins/nessus/189942
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=75&id=6001
- https://avd.aliyun.com/detail?id=AVD-2024-20272
- https://threatprotect.qualys.com/2024/01/11/cisco-unity-connection-unauthenticated-arbitrary-file-upload-vulnerability-cve-2024-20272/
- https://arcticwolf.com/resources/blog-uk/cve-2024-20272-critical-unauthenticated-arbitrary-file-upload-vulnerability-in-cisco-unity-connection/
- https://www.tenable.com/plugins/nessus/189942
- https://www.bleepingcomputer.com/news/security/cisco-says-critical-unity-connection-bug-lets-attackers-get-root/
- https://thehackernews.com/2024/01/cisco-fixes-high-risk-vulnerability.html
- https://cve.imfht.com/product/Cisco%20Unity%20Connection
---

# Cisco Unity Connection 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Z1vXiQKN6AjU4aTKFNsT_qfJTCZTfZLaDWZxHiQ3M6zm8BkJQ1PaFaQj8dj1fZuob6_c_K4QuYSEwYlaJrwQhAoLTOVHX-G6wHY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件上传
- **影响产品**：Cisco Unity Connection
- **收录日期**：2024-01-19
- **PoC 状态**：Not yet public

## 描述

Cisco Unity Connection（UC）是美国思科（Cisco）公司的一套语音留言平台。该平台可利用语音命令，以免提方式拨打电话或收听留言。 Cisco Unity Connection 存在安全漏洞，该漏洞源于基于 Web 的管理界面中存在漏洞，可能允许未经身份验证的远程攻击者将任意文件上传到受影响的系统并在底层操作系统上执行命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-cuc-unauth-afu-FROYsCsD
- https://www.tenablecloud.cn/plugins/nessus/189942
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=75&id=6001
- https://avd.aliyun.com/detail?id=AVD-2024-20272
- https://threatprotect.qualys.com/2024/01/11/cisco-unity-connection-unauthenticated-arbitrary-file-upload-vulnerability-cve-2024-20272/
- https://arcticwolf.com/resources/blog-uk/cve-2024-20272-critical-unauthenticated-arbitrary-file-upload-vulnerability-in-cisco-unity-connection/
- https://www.tenable.com/plugins/nessus/189942
- https://www.bleepingcomputer.com/news/security/cisco-says-critical-unity-connection-bug-lets-attackers-get-root/
- https://thehackernews.com/2024/01/cisco-fixes-high-risk-vulnerability.html
- https://cve.imfht.com/product/Cisco%20Unity%20Connection
