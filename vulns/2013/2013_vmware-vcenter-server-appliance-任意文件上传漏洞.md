---
title: VMware vCenter Server Appliance 任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: vmware
product: VMware vCenter Server
published: '2013-05-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YQjTT-9l6kAyINAWOGCl1YOIQzuE3qauN3_aY2w-dT6hEY_eGe27IouXzDihpS2-62M4iRQvoLQruY6j3OQaKpnuAGoG_SYKZfjlhTj92qU7
references:
- https://nvd.nist.gov/vuln/detail/CVE-2021-22005
- https://www.vmware.com/security/advisories/VMSA-2021-0020.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/cloud/VMware-vCenter-Server-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E-CVE-2021-22005.md
- https://blogs.vmware.com/vsphere/2021/09/vmsa-2021-0020-what-you-need-to-know.html
- https://www.tenable.com/plugins/nessus/153889
- https://thehackernews.com/2021/09/vmware-warns-of-critical-file-upload.html
- https://www.cnblogs.com/KHZ521/p/14451838.html
- https://zhuanlan.zhihu.com/p/415008671
- https://cloud.tencent.com/developer/article/1899771
- https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/23611
- https://github.com/Jun-5heng/CVE-2021-22005
- https://www.exploit-db.com/exploits/49602
---

# VMware vCenter Server Appliance 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YQjTT-9l6kAyINAWOGCl1YOIQzuE3qauN3_aY2w-dT6hEY_eGe27IouXzDihpS2-62M4iRQvoLQruY6j3OQaKpnuAGoG_SYKZfjlhTj92qU7) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：VMware vCenter Server
- **收录日期**：2013-05-01
- **PoC 状态**：Not yet public

## 描述

VMware vCenter Server是美国威睿（VMware）公司的一套服务器和虚拟化管理软件。该软件提供了一个用于管理VMware vSphere环境的集中式平台，可自动实施和交付虚拟基础架构。 VMware vCenter Server Appliance (vCSA) Update 1之前的5.1版本中存在漏洞。远程经过授权的攻击者可通过Virtual Appliance Management Interface (VAMI)web-接口的访问利用该漏洞创建或重写任意文件，进而可执行任意代码或造成拒绝服务。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2021-22005
- https://www.vmware.com/security/advisories/VMSA-2021-0020.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/cloud/VMware-vCenter-Server-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E-CVE-2021-22005.md
- https://blogs.vmware.com/vsphere/2021/09/vmsa-2021-0020-what-you-need-to-know.html
- https://www.tenable.com/plugins/nessus/153889
- https://thehackernews.com/2021/09/vmware-warns-of-critical-file-upload.html
- https://www.cnblogs.com/KHZ521/p/14451838.html
- https://zhuanlan.zhihu.com/p/415008671
- https://cloud.tencent.com/developer/article/1899771
- https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/23611
- https://github.com/Jun-5heng/CVE-2021-22005
- https://www.exploit-db.com/exploits/49602
