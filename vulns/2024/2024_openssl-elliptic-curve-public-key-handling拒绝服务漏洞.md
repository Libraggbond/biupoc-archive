---
title: OpenSSL Elliptic Curve Public Key Handling拒绝服务漏洞
cve: ''
severity: 中危
type: Dos
vendor: ''
product: ssl
published: '2024-02-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/oEXDw01ZjQfuGZjn55V4QRWak3ND_irCgyTAHFZJyqfvnqMfYGruOW7kfP28rfWNukN-jhk6mN4rjXs9upPTOXGddZnaMnekdnFzXao7TdRg5VVO
references:
- https://nvd.nist.gov/vuln/detail/cve-2022-0778
- https://explore.alas.aws.amazon.com/CVE-2022-0778.html
- https://www.sonicwall.com/blog/openssl-elliptic-curve-public-key-denial-of-service
- https://thehackernews.com/2022/03/new-infinite-loop-bug-in-openssl-could.html
- https://www.openssl.org/news/secadv/20220315.txt
- https://git.openssl.org/gitweb/?p=openssl.git;a=commitdiff;h=3118eb64934499d93db3230748a452351d1d9a65
- https://security.gentoo.org/glsa/202210-02
- https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2022-0002
- https://lists.debian.org/debian-lts-announce/2022/03/msg00023.html
---

# OpenSSL Elliptic Curve Public Key Handling拒绝服务漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oEXDw01ZjQfuGZjn55V4QRWak3ND_irCgyTAHFZJyqfvnqMfYGruOW7kfP28rfWNukN-jhk6mN4rjXs9upPTOXGddZnaMnekdnFzXao7TdRg5VVO) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Dos
- **影响产品**：ssl
- **收录日期**：2024-02-22
- **PoC 状态**：Not yet public

## 描述

OpenSSL库中存在拒绝服务漏洞。该漏洞是由于BN_mod_sqrt()函数中的验证不足导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/cve-2022-0778
- https://explore.alas.aws.amazon.com/CVE-2022-0778.html
- https://www.sonicwall.com/blog/openssl-elliptic-curve-public-key-denial-of-service
- https://thehackernews.com/2022/03/new-infinite-loop-bug-in-openssl-could.html
- https://www.openssl.org/news/secadv/20220315.txt
- https://git.openssl.org/gitweb/?p=openssl.git;a=commitdiff;h=3118eb64934499d93db3230748a452351d1d9a65
- https://security.gentoo.org/glsa/202210-02
- https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2022-0002
- https://lists.debian.org/debian-lts-announce/2022/03/msg00023.html
