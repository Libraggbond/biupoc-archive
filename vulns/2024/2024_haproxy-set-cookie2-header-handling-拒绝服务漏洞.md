---
title: HAProxy Set-Cookie2 Header Handling 拒绝服务漏洞
cve: ''
severity: 中危
type: Dos
vendor: ''
product: HAProxy
published: '2024-02-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ULNg4T9zraGzH-dMS10H4x6oB_cpSTIka_w_jw3POluSRTIZxtNAkocGLMxpFK7t5_6TR25kgcemxahC6c2AyVkig9R9uhGH_4RcRWzmDg
references:
- https://vulners.com/redhat/RHSA-2022:1021-CVE-2022-0711
- https://www.sentinelone.com/vulnerability-database/cve-2022-0711/
- https://bugzilla.redhat.com/show_bug.cgi?id=2053666
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:DOS:HAPROXY-SET-COOKIE2.html
- https://alas.aws.amazon.com/AL2/ALASHAPROXY2-2023-001.html
- https://security-tracker.debian.org/tracker/CVE-2022-0711
---

# HAProxy Set-Cookie2 Header Handling 拒绝服务漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ULNg4T9zraGzH-dMS10H4x6oB_cpSTIka_w_jw3POluSRTIZxtNAkocGLMxpFK7t5_6TR25kgcemxahC6c2AyVkig9R9uhGH_4RcRWzmDg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Dos
- **影响产品**：HAProxy
- **收录日期**：2024-02-22
- **PoC 状态**：Not yet public

## 描述

HAProxy中存在拒绝服务漏洞。该漏洞是由于对HTTP Set-Cookie2标头的检查不正确导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://vulners.com/redhat/RHSA-2022:1021-CVE-2022-0711
- https://www.sentinelone.com/vulnerability-database/cve-2022-0711/
- https://bugzilla.redhat.com/show_bug.cgi?id=2053666
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:DOS:HAPROXY-SET-COOKIE2.html
- https://alas.aws.amazon.com/AL2/ALASHAPROXY2-2023-001.html
- https://security-tracker.debian.org/tracker/CVE-2022-0711
