---
title: Xen PV Backend Driver 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: ''
product: Xen PV Backend Driver
published: '2016-04-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/WWS8t51LQar95DYxFfvoNL0rmHJh2KRXy6AjBL_HoVhevrZcmUymqEO7ZNGWiTZTr_fGpFhYAB8hDuGgFO52S6mepGtqi8pnyw
references:
- https://www.anquanke.com/post/id/307977
- https://xcp-ng.org/blog/2025/05/27/xsa-468-windows-pv-driver-vulnerabilities/
- https://gbhackers.com/xenserver-windows-vm-tools-flaw/
- https://cybersecuritynews.com/xenserver-vm-tools-windows-vulnerability/
- https://www.cvedetails.com/cve/CVE-2015-8550/
- https://www.securityweek.com/citrix-patches-dos-vulnerabilities-hypervisor/
- https://blackhat.com/docs/us-16/materials/us-16-Wilhelm-Xenpwn-Breaking-Paravirtualized-Devices.pdf
- https://xenbits.xen.org/xsa/advisory-148.html
- https://xenbits.xen.org/xsa/advisory-182.html
- https://www.csoonline.com/article/560995/critical-xen-hypervisor-flaw-endangers-virtualized-environments.html
---

# Xen PV Backend Driver 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WWS8t51LQar95DYxFfvoNL0rmHJh2KRXy6AjBL_HoVhevrZcmUymqEO7ZNGWiTZTr_fGpFhYAB8hDuGgFO52S6mepGtqi8pnyw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Xen PV Backend Driver
- **收录日期**：2016-04-14
- **PoC 状态**：Not yet public

## 描述

Xen是英国剑桥大学开发的一款开源的虚拟机监视器产品。该产品能够使不同和不兼容的操作系统运行在同一台计算机上，并支持在运行时进行迁移，保证正常运行并且避免宕机。 Xen中存在远程代码执行漏洞。当在系统中使用该程序提供PV Backend Driver时，本地攻击者可通过写入前端和后端之间共享的内存利用该漏洞造成拒绝服务（主机OS崩溃），或获取权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.anquanke.com/post/id/307977
- https://xcp-ng.org/blog/2025/05/27/xsa-468-windows-pv-driver-vulnerabilities/
- https://gbhackers.com/xenserver-windows-vm-tools-flaw/
- https://cybersecuritynews.com/xenserver-vm-tools-windows-vulnerability/
- https://www.cvedetails.com/cve/CVE-2015-8550/
- https://www.securityweek.com/citrix-patches-dos-vulnerabilities-hypervisor/
- https://blackhat.com/docs/us-16/materials/us-16-Wilhelm-Xenpwn-Breaking-Paravirtualized-Devices.pdf
- https://xenbits.xen.org/xsa/advisory-148.html
- https://xenbits.xen.org/xsa/advisory-182.html
- https://www.csoonline.com/article/560995/critical-xen-hypervisor-flaw-endangers-virtualized-environments.html
