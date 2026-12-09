---
title: 深信服运维安全管理系统 common.jsp 任意文件上传漏洞
cve: ''
severity: 高危
type: 任意上传
vendor: 深信服
product: 深信服运维安全管理系统
published: '2026-01-13'
poc: Public
language: http
source: https://vip.vulbox.com/detail/2010992219380649984
biupoc_url: https://poc.biu.life/ti/JfIits1UKAvguhXpW4ALraS0VP-jjZ1DM-K2k9xnAVzwAu99EOOMTiUAeQByONw1fbGfK8o6QRe1TXOwaVBf7g9P7OIqdEHrgQPjbyCydVnu5SgS5Dek8qB-M4sop6_H
references:
- https://github.com/master-abc/cve/issues/13
- https://nvd.nist.gov/vuln/detail/CVE-2025-15503
- https://avd.aliyun.com/detail?id=AVD-2025-15503
- https://www.gm7.org/archives/41400
- https://cve.imfht.com/detail/CVE-2025-15503
- https://pentest-tools.com/vulnerabilities-exploits/sangfor-osm-arbitrary-file-upload_28841
- https://cn-sec.com/archives/tag/%E8%BF%90%E7%BB%B4%E7%AE%A1%E7%90%86
- https://zone.ci/secarticles/wx/496154.html
- https://www.gm7.org/archives/29782
- https://cve.imfht.com/intel/535700
---

# 深信服运维安全管理系统 common.jsp 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JfIits1UKAvguhXpW4ALraS0VP-jjZ1DM-K2k9xnAVzwAu99EOOMTiUAeQByONw1fbGfK8o6QRe1TXOwaVBf7g9P7OIqdEHrgQPjbyCydVnu5SgS5Dek8qB-M4sop6_H) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意上传
- **影响产品**：深信服运维安全管理系统
- **收录日期**：2026-01-13
- **PoC 状态**：Public

## 描述

深信服运维安全管理系统 common.jsp 任意文件上传漏洞

## PoC

```http
POST /fort/trust/version/common/common.jsp HTTP/1.1
Host:
```

独立文件：[`pocs/2026/2026_深信服运维安全管理系统-common-jsp-任意文件上传漏洞.http`](../../pocs/2026/2026_深信服运维安全管理系统-common-jsp-任意文件上传漏洞.http)


## 参考链接

- 来源：https://vip.vulbox.com/detail/2010992219380649984
- https://github.com/master-abc/cve/issues/13
- https://nvd.nist.gov/vuln/detail/CVE-2025-15503
- https://avd.aliyun.com/detail?id=AVD-2025-15503
- https://www.gm7.org/archives/41400
- https://cve.imfht.com/detail/CVE-2025-15503
- https://pentest-tools.com/vulnerabilities-exploits/sangfor-osm-arbitrary-file-upload_28841
- https://cn-sec.com/archives/tag/%E8%BF%90%E7%BB%B4%E7%AE%A1%E7%90%86
- https://zone.ci/secarticles/wx/496154.html
- https://www.gm7.org/archives/29782
- https://cve.imfht.com/intel/535700
