---
title: kerberos 弱口令漏洞
cve: ''
severity: 严重
type: 弱口令
vendor: ''
product: kerberos
published: '2024-02-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VQhq5TCwFljE7J3SEvE_QUT6-jruqLC6IJJze6MkNgmjTnnlCB24nxS1xUy2SP5v_Q
references:
- https://www.hkcert.org/tc/security-bulletin/mit-kerberos-multiple-vulnerabilities
- https://cloud.tencent.com/developer/article/1760132
- https://www.tcrc.edu.tw/new/new-list/kerberos-cve-2014-6324-ms14-068
- https://www.netstarsec.com/kerberos%E5%86%8D%E7%8E%B0%E9%AB%98%E5%8D%B1%E6%BC%8F%E6%B4%9E%EF%BC%8C%E8%BA%AB%E4%BB%BD%E5%AE%89%E5%85%A8%E4%BA%9F%E9%9C%80%E9%98%B2%E6%8A%A4/
- https://attack.mitre.org/techniques/T1558/003/
- https://www.extrahop.com/resources/detections/kerberos-brute-force
- https://www.securonix.com/blog/hunting-kerbrute-analysis-detection-and-mitigation-of-kerberos-attacks-in-active-directory/
---

# kerberos 弱口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VQhq5TCwFljE7J3SEvE_QUT6-jruqLC6IJJze6MkNgmjTnnlCB24nxS1xUy2SP5v_Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：弱口令
- **影响产品**：kerberos
- **收录日期**：2024-02-22
- **PoC 状态**：Not yet public

## 描述

Kerberos是一种网络认证协议，主要用于在不安全的网络环境中，对用户和服务进行安全验证。这个协议为用户和服务提供了一种在网络通信中互相证实身份的方式。Kerberos协议是由麻省理工学院在20世纪80年代开发的，此后在各类企业环境和操作系统如Windows，Linux中被广泛应用。当攻击者获取到了Kerberos账号后，可导致机器权限失陷、敏感信息泄露等安全风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.hkcert.org/tc/security-bulletin/mit-kerberos-multiple-vulnerabilities
- https://cloud.tencent.com/developer/article/1760132
- https://www.tcrc.edu.tw/new/new-list/kerberos-cve-2014-6324-ms14-068
- https://www.netstarsec.com/kerberos%E5%86%8D%E7%8E%B0%E9%AB%98%E5%8D%B1%E6%BC%8F%E6%B4%9E%EF%BC%8C%E8%BA%AB%E4%BB%BD%E5%AE%89%E5%85%A8%E4%BA%9F%E9%9C%80%E9%98%B2%E6%8A%A4/
- https://attack.mitre.org/techniques/T1558/003/
- https://www.extrahop.com/resources/detections/kerberos-brute-force
- https://www.securonix.com/blog/hunting-kerbrute-analysis-detection-and-mitigation-of-kerberos-attacks-in-active-directory/
