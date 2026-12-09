---
title: SturGeoN Upload .php扩展名文件任意文件上传漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: SturGeoN
published: '2006-07-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/149ZtG0P4z0WUvNtR5kPSMqcrj5g4l2PURh24CEN7K1glb5JrEwNs2qRbwfl7Sm6had1uE_90Ria3m0rKUTM5dp1ycgPOhKvM-GE9Cy5iEKg
references:
- https://www.exploit-db.com/exploits/28143
- https://github.com/advisories/GHSA-6pjg-r8w7-49w9
- https://cve.imfht.com/detail/CVE-2006-3381?lang=en
- https://zone.ci/e/tags/index.php?page=4&tagname=%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E&line=25&tempid=11
---

# SturGeoN Upload .php扩展名文件任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/149ZtG0P4z0WUvNtR5kPSMqcrj5g4l2PURh24CEN7K1glb5JrEwNs2qRbwfl7Sm6had1uE_90Ria3m0rKUTM5dp1ycgPOhKvM-GE9Cy5iEKg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：SturGeoN
- **收录日期**：2006-07-07
- **PoC 状态**：Not yet public

## 描述

SturGeoN Upload可以使远程攻击者通过上传带.php扩展名的文件，然后再访问该文件，从而执行任意PHP代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/28143
- https://github.com/advisories/GHSA-6pjg-r8w7-49w9
- https://cve.imfht.com/detail/CVE-2006-3381?lang=en
- https://zone.ci/e/tags/index.php?page=4&tagname=%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E&line=25&tempid=11
