---
title: VMware ESXi/Workstation VMCI堆溢出漏洞
cve: ''
severity: 严重
type: 堆溢出
vendor: vmware
product: VMware ESXi Workstation
published: '2025-03-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LIJLOqfqou9F30sSnI_-n07i5Zxb7eDPNKN4GGrwPStqNasN2RFi-ZuRHNBXzAvjV23mN4bIJD_rT7onn6oRLbiJSvU
references:
- https://stack.chaitin.com/vuldb/detail/494ca297-679c-41eb-9730-da4a61f813ff
- https://nitc.dicp.ac.cn/info/1099/1481.htm
- https://www.secevery.com/toBugInfo?id=1896911092989083649
- https://net.xju.edu.cn/info/1158/1710.htm
- https://knowledge.broadcom.com/external/article/396355/vmsa20250004-multiple-vulnerabilities-in.html
- https://www.sangfor.com/farsight-labs-threat-intelligence/cybersecurity/cve-2025-22224-buffer-overflow-vulnerability
- https://www.secrss.com/articles/76327
- https://m.freebuf.com/news/423547.html
- https://cn-sec.com/archives/3804436.html
- https://www.tenablecloud.cn/plugins/nessus/242168
---

# VMware ESXi/Workstation VMCI堆溢出漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LIJLOqfqou9F30sSnI_-n07i5Zxb7eDPNKN4GGrwPStqNasN2RFi-ZuRHNBXzAvjV23mN4bIJD_rT7onn6oRLbiJSvU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：堆溢出
- **影响产品**：VMware ESXi Workstation
- **收录日期**：2025-03-04
- **PoC 状态**：Not yet public

## 描述

该漏洞存在于VMware ESXi和Workstation产品中的VMCI（Virtual Machine Communication Interface）组件的堆内存处理机制中。当系统处理特定的VMCI请求时，由于缺乏适当的边界检查，可能导致堆内存溢出。攻击者需要具有虚拟机的本地管理员权限才能利用此漏洞。该漏洞的根本原因是VMCI组件在处理内存分配时未能正确验证输入数据的大小。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/494ca297-679c-41eb-9730-da4a61f813ff
- https://nitc.dicp.ac.cn/info/1099/1481.htm
- https://www.secevery.com/toBugInfo?id=1896911092989083649
- https://net.xju.edu.cn/info/1158/1710.htm
- https://knowledge.broadcom.com/external/article/396355/vmsa20250004-multiple-vulnerabilities-in.html
- https://www.sangfor.com/farsight-labs-threat-intelligence/cybersecurity/cve-2025-22224-buffer-overflow-vulnerability
- https://www.secrss.com/articles/76327
- https://m.freebuf.com/news/423547.html
- https://cn-sec.com/archives/3804436.html
- https://www.tenablecloud.cn/plugins/nessus/242168
