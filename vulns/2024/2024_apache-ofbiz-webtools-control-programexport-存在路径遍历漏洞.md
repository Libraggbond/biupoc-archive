---
title: Apache OFBiz /webtools/control/ProgramExport 存在路径遍历漏洞
cve: ''
severity: 高危
type: 目录遍历
vendor: apache
product: Apache OFBiz
published: '2024-06-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wHNm1TUNCy4U4iBQ6hdFHWULeogytfjopD9uXl0VVxb27qGCgqu5PHlDmKfIV0UCXVecKj8eYhtnU2NmJlKvEDzvqcx-dDLPu9dLCJLZcCBLM1AY3jNTk4pdsX_TIKgP
references:
- https://poc.shuziguanxing.com/#/publicIssueInfo#issueId=11366
---

# Apache OFBiz /webtools/control/ProgramExport 存在路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wHNm1TUNCy4U4iBQ6hdFHWULeogytfjopD9uXl0VVxb27qGCgqu5PHlDmKfIV0UCXVecKj8eYhtnU2NmJlKvEDzvqcx-dDLPu9dLCJLZcCBLM1AY3jNTk4pdsX_TIKgP) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：目录遍历
- **影响产品**：Apache OFBiz
- **收录日期**：2024-06-04
- **PoC 状态**：Not yet public

## 描述

Apache OFBiz是美国阿帕奇（Apache）基金会的一套企业资源计划（ERP）系统。该系统提供了一整套基于Java的Web应用程序组件和工具。Apache OFBiz 18.12.14之前版本存在路径遍历漏洞，该漏洞源于对路径名限制不当。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://poc.shuziguanxing.com/#/publicIssueInfo#issueId=11366
