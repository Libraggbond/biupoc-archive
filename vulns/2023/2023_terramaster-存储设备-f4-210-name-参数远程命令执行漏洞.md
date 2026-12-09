---
title: Terramaster 存储设备 F4-210 name 参数远程命令执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: ''
product: Terramaster
published: '2023-06-12 16:26:55'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/pxY8ayuPCnbU7cbDc7Ys2hW9bcvPcxFBLk5J-9JExny94ufTqqcUt0vXUvMdy3KOfgLXNKf5e8p50Q7TscMdWxPtg9EBAShOWK8sL3YAUK-7SsR-IreVQ6KpPycN-Q
references:
- https://github.com/emadshanab/goby-poc6/blob/master/Terramaster-F4-210-name-RCE.json
- https://github.com/D-Haiming/gobypoc/blob/main/Terramaster-F4-210-name-RCE.json
- https://github.com/emadshanab/Goby_POC10
- https://github.com/cqr-cryeye-forks/goby-pocs
- https://app.opencve.io/cve/?vendor=terra-master
- https://nvd.nist.gov/vuln/detail/CVE-2022-24990
- https://www.sonicwall.com/blog/terramaster-remote-command-execution-vulnerability
- https://octagon.net/blog/2022/03/07/cve-2022-24990-terrmaster-tos-unauthenticated-remote-command-execution-via-php-object-instantiation/
---

# Terramaster 存储设备 F4-210 name 参数远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pxY8ayuPCnbU7cbDc7Ys2hW9bcvPcxFBLk5J-9JExny94ufTqqcUt0vXUvMdy3KOfgLXNKf5e8p50Q7TscMdWxPtg9EBAShOWK8sL3YAUK-7SsR-IreVQ6KpPycN-Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Terramaster
- **收录日期**：2023-06-12 16:26:55
- **PoC 状态**：Not yet public

## 描述

TerraMaster F2-210和F4-210是中国深圳市图美电子技术（Terramaster）公司的NAS（网络附属存储）设备。TerraMaster F2-210和F4-210存在任意命令执行漏洞，攻击者可通过敏感信息泄露伪造session来执行任意代码，获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/emadshanab/goby-poc6/blob/master/Terramaster-F4-210-name-RCE.json
- https://github.com/D-Haiming/gobypoc/blob/main/Terramaster-F4-210-name-RCE.json
- https://github.com/emadshanab/Goby_POC10
- https://github.com/cqr-cryeye-forks/goby-pocs
- https://app.opencve.io/cve/?vendor=terra-master
- https://nvd.nist.gov/vuln/detail/CVE-2022-24990
- https://www.sonicwall.com/blog/terramaster-remote-command-execution-vulnerability
- https://octagon.net/blog/2022/03/07/cve-2022-24990-terrmaster-tos-unauthenticated-remote-command-execution-via-php-object-instantiation/
