---
title: JeeWMS iconController.do 任意文件上传漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: jeewms
product: JeeWMS
published: '2025-04-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/D131gVRdUgXoFiTVAFc6PPBlZbNhvMlbSnrq4eTsKGRUxHjn2GLNi3gwMfgaBwGZe55NS9uktkjm31_P9rHtX3Moci6v_H_Utufzxg
references:
- https://mrxn.net/jswz/JeeWMS-iconController-upload-rce.html
- https://www.secevery.com/toBugInfo?id=1907387386675642369
- https://ddpoc.com/DVB-2025-8881.html
- https://cn-sec.com/archives/5069688.html
- https://cn-sec.com/archives/3960532.html
- https://mrxn.net/jswz/JeeWMS-commonController-upload-rce.html
- https://github.com/advisories/GHSA-7ph9-4h47-rqx5
- https://app.opencve.io/cve/?vendor=huayi-tec&product=jeewms
---

# JeeWMS iconController.do 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/D131gVRdUgXoFiTVAFc6PPBlZbNhvMlbSnrq4eTsKGRUxHjn2GLNi3gwMfgaBwGZe55NS9uktkjm31_P9rHtX3Moci6v_H_Utufzxg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：JeeWMS
- **收录日期**：2025-04-02
- **PoC 状态**：Not yet public

## 描述

命令执行漏洞是指攻击者通过构造特定的请求，使得服务器端执行非预期的命令，从而可能导致未授权的数据访问、权限提升、服务中断等严重后果。这种漏洞通常由于应用程序对用户输入的验证不充分或者对外部命令调用缺乏必要的安全控制而产生。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/JeeWMS-iconController-upload-rce.html
- https://www.secevery.com/toBugInfo?id=1907387386675642369
- https://ddpoc.com/DVB-2025-8881.html
- https://cn-sec.com/archives/5069688.html
- https://cn-sec.com/archives/3960532.html
- https://mrxn.net/jswz/JeeWMS-commonController-upload-rce.html
- https://github.com/advisories/GHSA-7ph9-4h47-rqx5
- https://app.opencve.io/cve/?vendor=huayi-tec&product=jeewms
