---
title: 红海eHR kqFile.mob 任意文件上传漏洞
cve: ''
severity: 高危
type: 文件上传
vendor: 红海云
product: 红海云eHR
published: '2024-07-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YKfMSqgDFmQJ7HEwu86J-NqfO-tsydBoGEvY393Mt88JPomRNXYkROCLDo1BFHlAtzES3x_BDyT-rpHBMYF1EWx9B2Lmw-cM
references: []
---

# 红海eHR kqFile.mob 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YKfMSqgDFmQJ7HEwu86J-NqfO-tsydBoGEvY393Mt88JPomRNXYkROCLDo1BFHlAtzES3x_BDyT-rpHBMYF1EWx9B2Lmw-cM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件上传
- **影响产品**：红海云eHR
- **收录日期**：2024-07-23
- **PoC 状态**：Not yet public

## 描述

红海云 eHR 系统中的 kqFile.mob 接口存在任意文件上传漏洞。攻击者可以通过发送特制的POST请求，利用该接口上传包含恶意代码的文件（例如JSP文件），并在服务器上执行该文件。由于缺乏对上传文件类型和路径的有效验证，攻击者能够上传并执行任意代码，从而控制服务器或进行其他恶意操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
