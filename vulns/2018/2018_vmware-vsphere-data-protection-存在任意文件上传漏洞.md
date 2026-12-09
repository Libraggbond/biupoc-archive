---
title: VMware vSphere Data Protection 存在任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: vmware
product: VMware vSphere Data Protection
published: '2018-01-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CELDoIl0GOcjg-v6WRCEwZC-Dlgoyszby9imu9eyVA8Hx6CmE1KjXW1ampehtpWDr067KhFFaWPEvQfKOFZTZ4GTtfHQLeeva7fMstfkasqH4lH7ln0
references:
- https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/23529
- https://www.govcert.gov.hk/tc/alerts_detail.php?id=251
- https://www.hkcert.org/tc/security-bulletin/vmware-vsphere-data-protection-multiple-vulnerabilities
- https://www.tzcert.go.tz/advisory/vmware-vsphere-data-protection-vdp-vulnerability
- https://developer.aliyun.com/article/205459
- https://www.tenable.com/plugins/nessus/100717
- https://serviceteamit.co.uk/news/vmware-issues-3-critical-patches-for-vsphere-data-protection/
---

# VMware vSphere Data Protection 存在任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CELDoIl0GOcjg-v6WRCEwZC-Dlgoyszby9imu9eyVA8Hx6CmE1KjXW1ampehtpWDr067KhFFaWPEvQfKOFZTZ4GTtfHQLeeva7fMstfkasqH4lH7ln0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：VMware vSphere Data Protection
- **收录日期**：2018-01-06
- **PoC 状态**：Not yet public

## 描述

EMC Avamar Server、EMC NetWorker Virtual Edition（NVE）和EMC Integrated Data Protection Appliance都是美国易安信（EMC）公司的产品。EMC Avamar Server是一套用于服务器的完全虚拟化的备份和恢复软件。NetWorker Virtual Edition（NVE）是一套统一备份和恢复软件的虚拟版。Integrated Data Protection Appliance是一套基于磁盘的备份和恢复解决方案。 多款EMC产品中存在任意文件上传漏洞。远程攻击者可利用该漏洞向服务器文件系统上的任意位置上传任意恶意的文件。以下产品和版本受到影响：EMC Avamar Server 7.1.x版本，7.2.x版本，7.3.x版本，7.4.x版本，7.5.0版本；EMC NetWorker Virtual Edition (NVE) 9.0.x版本，9.1.x版本，9.2.x版本；EMC Integrated Data Protection Appliance 2.0版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/23529
- https://www.govcert.gov.hk/tc/alerts_detail.php?id=251
- https://www.hkcert.org/tc/security-bulletin/vmware-vsphere-data-protection-multiple-vulnerabilities
- https://www.tzcert.go.tz/advisory/vmware-vsphere-data-protection-vdp-vulnerability
- https://developer.aliyun.com/article/205459
- https://www.tenable.com/plugins/nessus/100717
- https://serviceteamit.co.uk/news/vmware-issues-3-critical-patches-for-vsphere-data-protection/
