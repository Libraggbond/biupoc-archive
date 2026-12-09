---
title: X.Org libXv 多个远程代码执行漏洞
cve: ''
severity: 中危
type: 整数溢出
vendor: ''
product: X.Org libXv
published: '2013-06-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/GIrl0gane9MV8F-x9H0pPspPezeHHfHt0US63jMT-upaIhBSlZ8zo6ENpv68ByB7MhdPS-PGcqg3HVkKL6GXcsqxwAD7
references:
- https://nvd.nist.gov/vuln/detail/CVE-2013-1989
- https://nvd.nist.gov/vuln/detail/CVE-2013-2066
- https://www.debian.org/security/2013/dsa-2674
- https://security.gentoo.org/glsa/201704-03
- https://www.securityweek.com/xorg-library-flaws-allow-privilege-escalation-dos-attacks/
- https://www.cvedetails.com/product/25249/X-Libxv.html?vendor_id=8216
- https://zblog.zone.ci/?id=512322
- https://www.tenablecloud.cn/plugins/nessus/79560
- https://zone.ci/aliyun/ali_nvd/202123.html
- https://access.redhat.com/security/cve/cve-2013-2066
---

# X.Org libXv 多个远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GIrl0gane9MV8F-x9H0pPspPezeHHfHt0US63jMT-upaIhBSlZ8zo6ENpv68ByB7MhdPS-PGcqg3HVkKL6GXcsqxwAD7) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：整数溢出
- **影响产品**：X.Org libXv
- **收录日期**：2013-06-16
- **PoC 状态**：Not yet public

## 描述

X.Org libXv是X.Org基金会运作的一个X Video扩展专属的基于Xlib的客户端库。 X.org libXv 1.0.7及更早版本中存在多个整数溢出漏洞。具有X servers权限的攻击者可通过与(1) XvQueryPortAttributes，(2) XvListImageFormats，以及(3) XvCreateImage函数有关的向量利用该漏洞触发内存不足的分配和缓冲区溢出。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2013-1989
- https://nvd.nist.gov/vuln/detail/CVE-2013-2066
- https://www.debian.org/security/2013/dsa-2674
- https://security.gentoo.org/glsa/201704-03
- https://www.securityweek.com/xorg-library-flaws-allow-privilege-escalation-dos-attacks/
- https://www.cvedetails.com/product/25249/X-Libxv.html?vendor_id=8216
- https://zblog.zone.ci/?id=512322
- https://www.tenablecloud.cn/plugins/nessus/79560
- https://zone.ci/aliyun/ali_nvd/202123.html
- https://access.redhat.com/security/cve/cve-2013-2066
