---
title: VMware ESXi/Workstation/Fusion HGFS组件越界读取漏洞
cve: ''
severity: 高危
type: 越界访问
vendor: vmware
product: VMware ESXi Workstation Fusion
published: '2025-03-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dVVPSxSdUivggzjMTTcL9hcoj3Au5HBEv3Uo5OCOagAqw0Uv-AHZPiVJSs23BthLzeOIlzYZ29qQ-YaoGaBPMHMFdItfxn27vNMBfB9hAqpn31oK
references:
- https://stack.chaitin.com/vuldb/detail/d4314141-5a41-40d1-9967-7b4d04ad30f2
- https://www.venustech.com.cn/new_type/aqtg/20250306/28430.html
- https://www.secevery.com/toBugInfo?id=1896911102522736641
- https://avd.aliyun.com/detail?id=AVD-2025-22226
- https://www.secrss.com/articles/76327
- https://lmboke.com/archives/vmware-esxixin-xing-lou-dong-cve-2025-22224-22226li-yong-lian-yi-chu-xian-zai-ye-li-yong
- https://www.51cto.com/article/809973.html
- https://fidelissecurity.com/vulnerabilities/cve-2025-22226/
- https://kudelskisecurity.com/research/critical-vmware-esxi-workstation-fusion-vulnerabilities-seen-exploited-in-wild
- https://www.cisecurity.org/advisory/multiple-vulnerabilities-have-been-discovered-in-vmware-esxi-workstation-and-fusion-which-could-allow-for-local-code-execution_2025-019
- https://nordicdefender.com/blog/vmware-critical-vulnerabilities-esxi-workstation-fusion
- https://digital.nhs.uk/cyber-alerts/2025/cc-4627
- https://www.rapid7.com/blog/post/2025/03/04/etr-multiple-zero-day-vulnerabilities-in-broadcom-vmware-esxi-and-other-products/
---

# VMware ESXi/Workstation/Fusion HGFS组件越界读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dVVPSxSdUivggzjMTTcL9hcoj3Au5HBEv3Uo5OCOagAqw0Uv-AHZPiVJSs23BthLzeOIlzYZ29qQ-YaoGaBPMHMFdItfxn27vNMBfB9hAqpn31oK) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：越界访问
- **影响产品**：VMware ESXi Workstation Fusion
- **收录日期**：2025-03-04
- **PoC 状态**：Not yet public

## 描述

该漏洞存在于VMware ESXi、Workstation和Fusion产品的HGFS（Host-Guest File System）组件中。漏洞源于HGFS组件在处理文件系统请求时的越界读取问题。当系统处理特定的文件系统操作时，由于缺乏适当的边界检查，可能导致内存信息泄露。攻击者需要具有虚拟机管理员权限才能触发此漏洞。该漏洞的根本原因是HGFS组件在进行内存操作时未能正确验证访问边界。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/d4314141-5a41-40d1-9967-7b4d04ad30f2
- https://www.venustech.com.cn/new_type/aqtg/20250306/28430.html
- https://www.secevery.com/toBugInfo?id=1896911102522736641
- https://avd.aliyun.com/detail?id=AVD-2025-22226
- https://www.secrss.com/articles/76327
- https://lmboke.com/archives/vmware-esxixin-xing-lou-dong-cve-2025-22224-22226li-yong-lian-yi-chu-xian-zai-ye-li-yong
- https://www.51cto.com/article/809973.html
- https://fidelissecurity.com/vulnerabilities/cve-2025-22226/
- https://kudelskisecurity.com/research/critical-vmware-esxi-workstation-fusion-vulnerabilities-seen-exploited-in-wild
- https://www.cisecurity.org/advisory/multiple-vulnerabilities-have-been-discovered-in-vmware-esxi-workstation-and-fusion-which-could-allow-for-local-code-execution_2025-019
- https://nordicdefender.com/blog/vmware-critical-vulnerabilities-esxi-workstation-fusion
- https://digital.nhs.uk/cyber-alerts/2025/cc-4627
- https://www.rapid7.com/blog/post/2025/03/04/etr-multiple-zero-day-vulnerabilities-in-broadcom-vmware-esxi-and-other-products/
