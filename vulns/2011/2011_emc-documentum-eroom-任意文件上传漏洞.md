---
title: EMC Documentum eRoom 任意文件上传漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: EMC Documentum eRoom
published: '2011-11-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yI_1__x6majAbvOVoMDwPuJLacFkYbWMZbV0E8jg6UhSifacCZl63ifVi_gb16bsTx-TzSP893_wM8ZOM8M5b8pyCyO1Gp0B
references:
- https://cxsecurity.com/issue/WLB-2011110102
- https://www.cve.org/CVERecord?id=CVE-2011-2739
- https://vulnerability.circl.lu/vuln/cve-2011-2739
- https://cve.imfht.com/detail/CVE-2011-2739
---

# EMC Documentum eRoom 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yI_1__x6majAbvOVoMDwPuJLacFkYbWMZbV0E8jg6UhSifacCZl63ifVi_gb16bsTx-TzSP893_wM8ZOM8M5b8pyCyO1Gp0B) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：EMC Documentum eRoom
- **收录日期**：2011-11-10
- **PoC 状态**：Not yet public

## 描述

EMC Documentum eRoom是美国易安信（EMC）公司的一套基于Web的共享工作平台，项目人员可通过Web利用该平台存储项目内容、交流并共享观点、分配任务以及管理交付成果。EMC Documentum eRoom中存在任意文件上传漏洞。由于应用程序没有正确限制访问某些函数，攻击者可利用该漏洞上传任意文件及以管理员特权执行任意代码，成功的利用该漏洞将会危害受影响的计算机。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cxsecurity.com/issue/WLB-2011110102
- https://www.cve.org/CVERecord?id=CVE-2011-2739
- https://vulnerability.circl.lu/vuln/cve-2011-2739
- https://cve.imfht.com/detail/CVE-2011-2739
