---
title: Fortinet FortiOS和FortiProxy 堆缓冲区下溢漏洞
cve: ''
severity: 严重
type: 缓冲区溢出
vendor: fortinet
product: Fortinet FortiOS
published: '2023-03-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/c7qqFmk-xr9caCFHHuS7EBqFcGOQF8A2pWxVfvOZV6hpD91bAZ0bvymaFaecHogCe_UzJXDhv-FVlyFxidLy2rcJIErl5UlXa2mF
references:
- https://www.fortiguard.com/psirt/FG-IR-23-001
- https://nvd.nist.gov/vuln/detail/CVE-2023-25610
- https://stack.chaitin.com/vuldb/detail/6456a08d-fa5d-4448-ac4f-e0b54601d308
- https://avd.aliyun.com/detail?id=AVD-2023-25610
- https://www.secevery.com/toBugInfo?id=1904714792046477313
- https://threatprotect.qualys.com/2023/03/09/fortios-and-fortiproxy-heap-buffer-underflow-vulnerability-cve-2023-25610/
- https://cyberthint.io/fortios-fortiproxy-heap-buffer-underflow-vulnerability/
- https://digital.nhs.uk/cyber-alerts/2023/cc-4278
- https://ndc.neepu.edu.cn/info/1052/1780.htm
- https://www.tenable.com/plugins/nessus/172390
---

# Fortinet FortiOS和FortiProxy 堆缓冲区下溢漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/c7qqFmk-xr9caCFHHuS7EBqFcGOQF8A2pWxVfvOZV6hpD91bAZ0bvymaFaecHogCe_UzJXDhv-FVlyFxidLy2rcJIErl5UlXa2mF) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：缓冲区溢出
- **影响产品**：Fortinet FortiOS
- **收录日期**：2023-03-09
- **PoC 状态**：Not yet public

## 描述

FortiOS 和 FortiProxy 的管理界面接口中存在一处堆缓冲区下溢漏洞，远程且未经过授权的攻击者若能通过HTTP(s) 协议访问到 FortiOS 和 FortiProxy 管理台，则可能利用此漏洞在目标服务器上执行任意恶意代码，或者进行拒绝服务（DoS）攻击。Fortinet受影响的产品版本包括：FortiOS 7.2.0 - 7.2.3，FortiOS 7.0.0 - 7.0.9，FortiOS 6.4.0 - 6.4.11，FortiOS 6.2.0 - 6.2.12，FortiOS 6.0 所有版本，FortiProxy 7.2.0 - 7.2.2，FortiProxy 7.0.0 - 7.0.8，FortiProxy 2.0.0 - 2.0.11，FortiProxy 1.2 所有版本，FortiProxy 1.1 所有版本

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.fortiguard.com/psirt/FG-IR-23-001
- https://nvd.nist.gov/vuln/detail/CVE-2023-25610
- https://stack.chaitin.com/vuldb/detail/6456a08d-fa5d-4448-ac4f-e0b54601d308
- https://avd.aliyun.com/detail?id=AVD-2023-25610
- https://www.secevery.com/toBugInfo?id=1904714792046477313
- https://threatprotect.qualys.com/2023/03/09/fortios-and-fortiproxy-heap-buffer-underflow-vulnerability-cve-2023-25610/
- https://cyberthint.io/fortios-fortiproxy-heap-buffer-underflow-vulnerability/
- https://digital.nhs.uk/cyber-alerts/2023/cc-4278
- https://ndc.neepu.edu.cn/info/1052/1780.htm
- https://www.tenable.com/plugins/nessus/172390
