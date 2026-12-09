---
title: Creality / 未授权访问漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: Creality
published: '2025-04-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8JocRhbDQu4vGh9OtWWCNAVa8-Mz4RS3Pb64elDUlNB_FOXyqoUdFdUSWIUwzQh_8ra3njkvB3mCWWc
references:
- https://cve.imfht.com/vendor/Creality
- https://cve.imfht.com/detail/CVE-2025-10716
- https://www.cve.org/CVERecord?id=CVE-2025-10716
- https://nvd.nist.gov/vuln/detail/CVE-2025-10716
- https://cve.imfht.com/detail/CVE-2025-10716?lang=en
---

# Creality / 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8JocRhbDQu4vGh9OtWWCNAVa8-Mz4RS3Pb64elDUlNB_FOXyqoUdFdUSWIUwzQh_8ra3njkvB3mCWWc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Creality
- **收录日期**：2025-04-30
- **PoC 状态**：Not yet public

## 描述

深圳市创想三维科技有限公司推出的3D打印机具有web管理平台。该平台未设置权限管理，导致攻击者可以任意访问暴露在网络的资产，造成摄像头泄露、历史打印数据泄露、打印模型泄露，攻击者可以任意操作包括开关风扇灯光、调整风扇速率、控制设备温度，甚至损坏物理设备。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/vendor/Creality
- https://cve.imfht.com/detail/CVE-2025-10716
- https://www.cve.org/CVERecord?id=CVE-2025-10716
- https://nvd.nist.gov/vuln/detail/CVE-2025-10716
- https://cve.imfht.com/detail/CVE-2025-10716?lang=en
