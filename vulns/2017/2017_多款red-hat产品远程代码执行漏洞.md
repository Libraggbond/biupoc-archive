---
title: 多款Red Hat产品远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: Red Hat
published: '2017-11-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/OL8kmf6c9CnSG7pshIXyHc2hr1m9Szf-m8AaD6sazyW-dsstYBQ5utSXo7kcD6Dnt8Podk0iByyBPz4Wx103JXJf8gUQxg
references:
- https://access.redhat.com/zh_CN/security/vulnerabilities/RHSB-2021-009
- https://www.51cto.com/article/176959.html
- https://www.hkcert.org/tc/security-bulletin/redhat-linux-kernel-multiple-vulnerabilities_20260508
- https://www.tenablecloud.cn/plugins/nessus/305957
- https://www.citysz.net/keji/2022/0105/202273269.html
- https://cloud.tencent.com/developer/article/1088996
- https://finance.sina.com.cn/tech/2022-06-07/doc-imizirau7045472.shtml
- https://www.anquanke.com/post/id/145201
- https://access.redhat.com/articles/7133022
- https://access.redhat.com/zh_CN/security/vulnerabilities
- https://access.redhat.com/errata/RHSA-2026:8458
- https://www.hkcert.org/security-bulletin/redhat-linux-kernel-multiple-vulnerabilities_20260302
- https://www.crn.com/news/security/2024/red-hat-warns-about-remote-code-execution-flaws-impacting-enterprise-linux
---

# 多款Red Hat产品远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OL8kmf6c9CnSG7pshIXyHc2hr1m9Szf-m8AaD6sazyW-dsstYBQ5utSXo7kcD6Dnt8Podk0iByyBPz4Wx103JXJf8gUQxg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Red Hat
- **收录日期**：2017-11-10
- **PoC 状态**：Not yet public

## 描述

Red Hat JBoss A-MQ 6.x; BPM Suite (BPMS) 6.x; BRMS 6.x and 5.x; Data Grid (JDG) 6.x; Data Virtualization (JDV) 6.x and 5.x; Enterprise Application Platform 6.x, 5.x, and 4.3.x; Fuse 6.x; Fuse Service Works (FSW) 6.x; Operations Network (JBoss ON) 3.x; Portal 6.x; SOA Platform (SOA-P) 5.x; Web Server (JWS) 3.x; Red Hat OpenShift/xPAAS 3.x; and Red Hat Subscription Asset Manager 1.3 allow remote attackers to execute arbitrary commands via a crafted serialized Java object, related to the Apache Commons Collections (ACC) library.

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://access.redhat.com/zh_CN/security/vulnerabilities/RHSB-2021-009
- https://www.51cto.com/article/176959.html
- https://www.hkcert.org/tc/security-bulletin/redhat-linux-kernel-multiple-vulnerabilities_20260508
- https://www.tenablecloud.cn/plugins/nessus/305957
- https://www.citysz.net/keji/2022/0105/202273269.html
- https://cloud.tencent.com/developer/article/1088996
- https://finance.sina.com.cn/tech/2022-06-07/doc-imizirau7045472.shtml
- https://www.anquanke.com/post/id/145201
- https://access.redhat.com/articles/7133022
- https://access.redhat.com/zh_CN/security/vulnerabilities
- https://access.redhat.com/errata/RHSA-2026:8458
- https://www.hkcert.org/security-bulletin/redhat-linux-kernel-multiple-vulnerabilities_20260302
- https://www.crn.com/news/security/2024/red-hat-warns-about-remote-code-execution-flaws-impacting-enterprise-linux
