---
title: Attachmate Verastream Host Integrator 任意文件上传漏洞
cve: ''
severity: 中危
type: 路径遍历
vendor: ''
product: Attachmate Verastream Host Integrator
published: '2013-11-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Ns64fj2A1muW9y_z25cvUCisPuavb0BZgO6AVs8xAqI1zbQSyoH-v1NQcu8Lnn1TPgC2Ewk3kH4i-NoDKgrJpuBv4IcyzVLOctXMa18gOdpPmU5bj_b-Tfo
references:
- https://www.kb.cert.org/vuls/id/436214
- https://avd.aliyun.com/product?prod=verastream_host_integrator
- https://cve.imfht.com/detail/CVE-2013-3626
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=1691&id=36
- https://feedly.com/cve/CVE-2013-3626
- https://cve.imfht.com/product/Verastream%20Host%20Integrator.?lang=en
---

# Attachmate Verastream Host Integrator 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Ns64fj2A1muW9y_z25cvUCisPuavb0BZgO6AVs8xAqI1zbQSyoH-v1NQcu8Lnn1TPgC2Ewk3kH4i-NoDKgrJpuBv4IcyzVLOctXMa18gOdpPmU5bj_b-Tfo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：路径遍历
- **影响产品**：Attachmate Verastream Host Integrator
- **收录日期**：2013-11-06
- **PoC 状态**：Not yet public

## 描述

Attachmate Verastream Host Integrator（VHI）是美国Attachmate公司的一套主机集成工具。该工具可通过XML、网络服务等组件实现中型、大型主机集成，并可对其进行更新，例如重新编写应用、重新托管应用等。 Attachmate VHI 6.0至7.5 SP 1 HF 1版本中的Session Server中存在目录遍历漏洞。远程攻击者可通过发送特制的消息到服务器利用该漏洞上传并执行任意文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.kb.cert.org/vuls/id/436214
- https://avd.aliyun.com/product?prod=verastream_host_integrator
- https://cve.imfht.com/detail/CVE-2013-3626
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=1691&id=36
- https://feedly.com/cve/CVE-2013-3626
- https://cve.imfht.com/product/Verastream%20Host%20Integrator.?lang=en
