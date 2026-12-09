---
title: Juniper Networks Junos OS SRX 信息泄露漏洞
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: ''
product: Juniper Networks Junos OS SRX
published: '2025-01-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ZbPdVK1UqxlZXsMPI3F-Qe9iAivONJu0AoZZFQsl_s5rkwwTN81SJJZ9KyvA_FzSb-wqPhlC1Fpkv2ozy0cjL8ujvj9A80QAoAgA
references:
- https://supportportal.juniper.net/s/article/2025-01-Security-Bulletin-Junos-OS-SRX-Series-Low-privileged-user-able-to-access-highly-sensitive-information-on-file-system-CVE-2025-21592
- https://zone.ci/aliyun/ali_nvd/131170.html
- https://www.knowsafe.com/ti/info/0/989489
- https://www.hkcert.org/tc/security-bulletin/juniper-junos-os-multiple-vulnerabilities_20260116
- https://supportportal.juniper.net/s/article/2023-08-Out-of-Cycle-Security-Bulletin-Junos-OS-SRX-Series-and-EX-Series-Multiple-vulnerabilities-in-J-Web-can-be-combined-to-allow-a-preAuth-Remote-Code-Execution
- https://nvd.nist.gov/vuln/detail/CVE-2025-21592
- https://www.hkcert.org/tc/security-bulletin/juniper-junos-os-multiple-vulnerabilities_20250711
- https://blog.csdn.net/We8__/article/details/137817971
- https://www.juniper.net/documentation/cn/zh/software/junos/release-notes/22.4/junos-release-notes-22.4r3/topics/resolved-issues/srx-resolved-issues-cover.html
- https://avd.aliyun.com/detail?id=AVD-2023-36831
---

# Juniper Networks Junos OS SRX 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZbPdVK1UqxlZXsMPI3F-Qe9iAivONJu0AoZZFQsl_s5rkwwTN81SJJZ9KyvA_FzSb-wqPhlC1Fpkv2ozy0cjL8ujvj9A80QAoAgA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：Juniper Networks Junos OS SRX
- **收录日期**：2025-01-11
- **PoC 状态**：Not yet public

## 描述

Juniper Networks Junos OS SRX是美国瞻博网络（Juniper Networks）公司的一套专用于该公司的硬件设备的网络操作系统。该操作系统提供了安全编程接口和Junos SDK。 Juniper Networks Junos OS SRX存在信息泄露漏洞，该漏洞源于命令行界面对敏感文件内容的不当暴露，允许低权限用户通过特定命令查看并潜在利用敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://supportportal.juniper.net/s/article/2025-01-Security-Bulletin-Junos-OS-SRX-Series-Low-privileged-user-able-to-access-highly-sensitive-information-on-file-system-CVE-2025-21592
- https://zone.ci/aliyun/ali_nvd/131170.html
- https://www.knowsafe.com/ti/info/0/989489
- https://www.hkcert.org/tc/security-bulletin/juniper-junos-os-multiple-vulnerabilities_20260116
- https://supportportal.juniper.net/s/article/2023-08-Out-of-Cycle-Security-Bulletin-Junos-OS-SRX-Series-and-EX-Series-Multiple-vulnerabilities-in-J-Web-can-be-combined-to-allow-a-preAuth-Remote-Code-Execution
- https://nvd.nist.gov/vuln/detail/CVE-2025-21592
- https://www.hkcert.org/tc/security-bulletin/juniper-junos-os-multiple-vulnerabilities_20250711
- https://blog.csdn.net/We8__/article/details/137817971
- https://www.juniper.net/documentation/cn/zh/software/junos/release-notes/22.4/junos-release-notes-22.4r3/topics/resolved-issues/srx-resolved-issues-cover.html
- https://avd.aliyun.com/detail?id=AVD-2023-36831
