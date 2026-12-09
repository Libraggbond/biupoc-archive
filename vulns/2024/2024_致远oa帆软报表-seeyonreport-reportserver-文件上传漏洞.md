---
title: 致远OA帆软报表 /seeyonreport/ReportServer 文件上传漏洞
cve: ''
severity: 严重
type: HW-2023,文件上传
vendor: 致远
product: 致远OA帆软报表
published: '2024-07-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LMvCJdUCT33Fop-t2PLDnLSl9Uc6J9R6HxenNl194DNEYSZDwsy48t005s3s57koY2KvjoW_PpgfyKrRF56xPldfPCLMErZMfWf4VCSKbPo-Vivkhl8wea5g
references:
- https://gobysec.net/updates#SeeyonOA
---

# 致远OA帆软报表 /seeyonreport/ReportServer 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LMvCJdUCT33Fop-t2PLDnLSl9Uc6J9R6HxenNl194DNEYSZDwsy48t005s3s57koY2KvjoW_PpgfyKrRF56xPldfPCLMErZMfWf4VCSKbPo-Vivkhl8wea5g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：HW-2023,文件上传
- **影响产品**：致远OA帆软报表
- **收录日期**：2024-07-10
- **PoC 状态**：Not yet public

## 描述

致远 OA 是一款协同管理软件，是面向中型、大型集团型组织的数字化协同运营平台。该漏洞是由于接口ReportServer对上传文件未进行严格的校验导致系统存在任意文件上传漏洞。未经身份验证的攻击者利用该漏洞远程发送精心构造的后门文件，获得目标服务器的权限，在目标系统上执行任意代码，实现远程代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#SeeyonOA
