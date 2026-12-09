---
title: X.Org libdmx 多个远程代码执行漏洞
cve: ''
severity: 中危
type: 整数溢出
vendor: ''
product: X.Org libdmx
published: '2013-06-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gEATR_YXaAnAxxiaPMCEAwNjRgQYWDLT4d1jh29MRrmTCbrYFd3wj1Sa4yvqXD9_ysu8Hr7tZa6rM-wzdsjL4rwu0U2R3A
references:
- https://nvd.nist.gov/vuln/detail/CVE-2013-1992
- https://zone.ci/aliyun/ali_nvd/202116.html
- https://access.redhat.com/solutions/526743
- https://ubuntu.com/security/notices/USN-1852-1
- https://www.suse.com/security/cve/CVE-2013-1992.html
- https://www.debian.org/security/2013/dsa-2673
- https://alas.aws.amazon.com/ALAS-2014-452.html
- http://202.112.51.190:8080/vulns/3?related=VHN-61996
- https://www.cvedetails.com/version-list/8216/25252/1/X-Libdmx.html
- https://www.cvedetails.com/version/1598068/X-Libdmx-1.1.2.html
---

# X.Org libdmx 多个远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gEATR_YXaAnAxxiaPMCEAwNjRgQYWDLT4d1jh29MRrmTCbrYFd3wj1Sa4yvqXD9_ysu8Hr7tZa6rM-wzdsjL4rwu0U2R3A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：整数溢出
- **影响产品**：X.Org libdmx
- **收录日期**：2013-06-16
- **PoC 状态**：Not yet public

## 描述

libdmx是X.Org基金会运作的一个X专属的DMX扩展接口。 X.org libdmx 1.1.2及更早版本中存在多个整数溢出漏洞。具有X servers权限的攻击者可通过与(1) DMXGetScreenAttributes，(2) DMXGetWindowAttributes，以及(3) DMXGetInputAttributes函数有关的向量利用该漏洞触发内存不足的分配和缓冲区溢出。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2013-1992
- https://zone.ci/aliyun/ali_nvd/202116.html
- https://access.redhat.com/solutions/526743
- https://ubuntu.com/security/notices/USN-1852-1
- https://www.suse.com/security/cve/CVE-2013-1992.html
- https://www.debian.org/security/2013/dsa-2673
- https://alas.aws.amazon.com/ALAS-2014-452.html
- http://202.112.51.190:8080/vulns/3?related=VHN-61996
- https://www.cvedetails.com/version-list/8216/25252/1/X-Libdmx.html
- https://www.cvedetails.com/version/1598068/X-Libdmx-1.1.2.html
