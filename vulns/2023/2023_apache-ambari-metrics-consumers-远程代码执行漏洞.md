---
title: Apache Ambari Metrics Consumers 远程代码执行漏洞
cve: ''
severity: 高危
type: 其他
vendor: apache
product: Apache Ambari
published: '2023-07-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/WA-Tp-79Qe7kswyEFwCFMw8gUu0Ee-qfi25bwMqwZVECZ9YSoQ92vb4SEY7GJ7_nAuF-4QokPOrQQVZVns7H8GyNtY4TFzP_EypAnt2BNtHIC7Q
references:
- https://lists.apache.org/thread/302c4hwfjy9lx63jrbhcdx948pxc54l1
- https://seclists.org/oss-sec/2023/q3/20
- https://avd.aliyun.com/detail?id=AVD-2022-45855
- https://www.cve.org/CVERecord?id=CVE-2022-45855
- https://avd.aliyun.com/detail?id=AVD-2024-51941
- https://lists.apache.org/thread/xq50nlff7o7z1kq3y637clzzl6mjhl8j
- https://nvd.nist.gov/vuln/detail/CVE-2022-45855
---

# Apache Ambari Metrics Consumers 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WA-Tp-79Qe7kswyEFwCFMw8gUu0Ee-qfi25bwMqwZVECZ9YSoQ92vb4SEY7GJ7_nAuF-4QokPOrQQVZVns7H8GyNtY4TFzP_EypAnt2BNtHIC7Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：Apache Ambari
- **收录日期**：2023-07-12
- **PoC 状态**：Not yet public

## 描述

Apache Ambari 的Metrics Consumers中存在SpringEL 注入缺陷，此漏洞允许恶意的经过身份验证的用户远程执行任意代码

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://lists.apache.org/thread/302c4hwfjy9lx63jrbhcdx948pxc54l1
- https://seclists.org/oss-sec/2023/q3/20
- https://avd.aliyun.com/detail?id=AVD-2022-45855
- https://www.cve.org/CVERecord?id=CVE-2022-45855
- https://avd.aliyun.com/detail?id=AVD-2024-51941
- https://lists.apache.org/thread/xq50nlff7o7z1kq3y637clzzl6mjhl8j
- https://nvd.nist.gov/vuln/detail/CVE-2022-45855
