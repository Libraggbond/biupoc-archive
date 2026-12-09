---
title: 广联达OA /Mail/Services/EmailAccountOrgUserService.asmx/GetUserEmailByOrgEmails XML 外部实体注入漏洞
cve: ''
severity: 高危
type: XML外部实体注入
vendor: 广联达
product: 广联达OA
published: '2026-06-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/abgGkvSC3qEk0Twk2AJrRF0_nUzrrRS9YzRrHUPC_CdP1mPkPjZik3RJNvc-PU_wUciFZvI7GrGT7mJGZN7RdyqJugCM7-cpv7lBxkDEUMbiBEBiC3Em750fslMTPS0KglTrT6Z-xhb6aHhnI-fDdz3dG5yvd1MCuMxs
references:
- https://gobysec.net/updates#
---

# 广联达OA /Mail/Services/EmailAccountOrgUserService.asmx/GetUserEmailByOrgEmails XML 外部实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/abgGkvSC3qEk0Twk2AJrRF0_nUzrrRS9YzRrHUPC_CdP1mPkPjZik3RJNvc-PU_wUciFZvI7GrGT7mJGZN7RdyqJugCM7-cpv7lBxkDEUMbiBEBiC3Em750fslMTPS0KglTrT6Z-xhb6aHhnI-fDdz3dG5yvd1MCuMxs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XML外部实体注入
- **影响产品**：广联达OA
- **收录日期**：2026-06-25
- **PoC 状态**：Not yet public

## 描述

广联达科技股份有限公司（Glodon）是中国领先的数字化建筑平台服务商，专注于为建筑行业提供全生命周期的信息化解决方案。其 /Mail/Services/EmailAccountOrgUserService.asmx 接口下的 GetUserEmailByOrgEmails 方法在处理用户提交的 xmlOrgEmails 参数时，未对 XML 数据进行充分的安全过滤，存在 XML 外部实体注入（XXE）漏洞，攻击者可利用该漏洞读取服务器敏感文件或发起内部网络探测。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#
