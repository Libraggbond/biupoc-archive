---
title: Hikvision Intercom Broadcasting System 路径遍历漏洞
cve: ''
severity: 中危
type: 路径遍历
vendor: 海康威视
product: Hikvision Intercom Broadcasting System
published: '2023-12-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CfIE7ZG6C7ZeXiPf9QTHV9ksaifQj8E_2_Qgy1-Ku0rX4fYMhaJuMuJnTvWtfDwbpMtKxO-VP4j4ZBonzxJUY0oNxOwUcFpnW7EmQSY0quHcug
references:
- https://stack.chaitin.com/vuldb/detail/2413237e-0660-4813-953b-7238303db1a6
- https://avd.aliyun.com/detail?id=AVD-2023-6893
- https://nvd.nist.gov/vuln/detail/CVE-2023-6893
- https://www.cvedetails.com/cve/CVE-2023-6893/
- https://vuldb.com/?id.248252
- https://fortiguard.fortinet.com/encyclopedia/ips/55833
- https://cve.imfht.com/detail/CVE-2023-6893?lang=en
- https://github.com/trickest/cve/blob/main/2023/CVE-2023-6893.md
- https://stack.chaitin.com/poc/detail/4466
- https://dbugs.ptsecurity.com/vulnerability/PT-2023-32803
---

# Hikvision Intercom Broadcasting System 路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CfIE7ZG6C7ZeXiPf9QTHV9ksaifQj8E_2_Qgy1-Ku0rX4fYMhaJuMuJnTvWtfDwbpMtKxO-VP4j4ZBonzxJUY0oNxOwUcFpnW7EmQSY0quHcug) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：路径遍历
- **影响产品**：Hikvision Intercom Broadcasting System
- **收录日期**：2023-12-18
- **PoC 状态**：Not yet public

## 描述

Hikvision Intercom Broadcasting System是中国海康威视（Hikvision）公司的一个对讲广播系统。 Hikvision Intercom Broadcasting System 3.0.3_20201113_RELEASE(HIK)版本存在路径遍历漏洞，该漏洞源于文件/php/exportrecord.php的参数downname会导致路径遍历。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/2413237e-0660-4813-953b-7238303db1a6
- https://avd.aliyun.com/detail?id=AVD-2023-6893
- https://nvd.nist.gov/vuln/detail/CVE-2023-6893
- https://www.cvedetails.com/cve/CVE-2023-6893/
- https://vuldb.com/?id.248252
- https://fortiguard.fortinet.com/encyclopedia/ips/55833
- https://cve.imfht.com/detail/CVE-2023-6893?lang=en
- https://github.com/trickest/cve/blob/main/2023/CVE-2023-6893.md
- https://stack.chaitin.com/poc/detail/4466
- https://dbugs.ptsecurity.com/vulnerability/PT-2023-32803
