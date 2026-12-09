---
title: Cisco AnyConnect Secure Mobility Client for Mac OS 后置链接漏洞
cve: ''
severity: 中危
type: 路径遍历
vendor: apple
product: Cisco AnyConnect Secure Mobility Client
published: '2022-02-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SMsHDyM4NeJmfXD52_3FyjyadvpDRqozMUgalTkOk--mZWeuDE8bxZSR4ufE1t_8nYKs5DsMkkIrqHengD-w14xecimYEbENwGqTTaHqLyz_v2imE7OpvrLRQwCwLk-a
references:
- http://zone.ci/vulns/ys/327270.html
- https://cve.imfht.com/detail/CVE-2020-3432
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-anyconnect-mac-dos-36s2y3Lv.html
- https://www.tenablecloud.cn/plugins/nessus/85268
- https://vulmon.com/searchpage?q=cisco+anyconnect+secure+mobility+client+-&sortby=bydate
- https://www.cisco.com/c/en/us/support/security/anyconnect-secure-mobility-client/products-security-advisories-list.html
- https://www.netentsec.com/support/show-loopholeupgrade-3238.html
---

# Cisco AnyConnect Secure Mobility Client for Mac OS 后置链接漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SMsHDyM4NeJmfXD52_3FyjyadvpDRqozMUgalTkOk--mZWeuDE8bxZSR4ufE1t_8nYKs5DsMkkIrqHengD-w14xecimYEbENwGqTTaHqLyz_v2imE7OpvrLRQwCwLk-a) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：路径遍历
- **影响产品**：Cisco AnyConnect Secure Mobility Client
- **收录日期**：2022-02-08
- **PoC 状态**：Not yet public

## 描述

Cisco AnyConnect Secure Mobility Client for Mac OS是美国思科（Cisco）公司的一款基于Mac OS平台的可通过任何设备安全访问网络和应用的安全移动客户端。 Cisco AnyConnect Secure Mobility Client for Mac OS 4.9.00086之前版本中的卸载程序组件存在后置链接漏洞，该漏洞源于程序未正确处理目录路径。攻击者可通过在特定路径上创建指向目标文件的符号链接利用该漏洞破坏文件的内容，进而导致拒绝服务。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- http://zone.ci/vulns/ys/327270.html
- https://cve.imfht.com/detail/CVE-2020-3432
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-anyconnect-mac-dos-36s2y3Lv.html
- https://www.tenablecloud.cn/plugins/nessus/85268
- https://vulmon.com/searchpage?q=cisco+anyconnect+secure+mobility+client+-&sortby=bydate
- https://www.cisco.com/c/en/us/support/security/anyconnect-secure-mobility-client/products-security-advisories-list.html
- https://www.netentsec.com/support/show-loopholeupgrade-3238.html
