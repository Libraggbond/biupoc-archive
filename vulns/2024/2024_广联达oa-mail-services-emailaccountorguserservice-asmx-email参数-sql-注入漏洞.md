---
title: 广联达OA /Mail/Services/EmailAccountOrgUserService.asmx email参数 SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,两高一弱
vendor: 广联达
product: 广联达OA
published: '2024-08-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Th26H1lclmsG-gsJOkSdtM5fWHkDjyl7Es5InVc_TkJi5Qi9dHn15_VQV0v1NN_pPMy-zoRrhqRoOjXcx3r_Bnk9pLuSI9_-7W2Cd_hkvnGojC3hc_YF62qFx1-UwyN9ILpQnKwsTKuV
references:
- https://cn-sec.com/archives/2302186.html
- https://cn-sec.com/archives/4099643.html
- https://deded.de/archives/49c0f723-b899-423c-a688-88bdf106a93e
- https://blog.csdn.net/weixin_43567873/article/details/136523515
- https://cn-sec.com/archives/3256941.html
- https://cn-sec.com/archives/3361417.html
- https://github.com/OracleNep/GlodonScan
- https://github.com/0day404/HV-2024-POC/blob/main/%E5%B9%BF%E8%81%94%E8%BE%BEoa%20sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E%20.md
---

# 广联达OA /Mail/Services/EmailAccountOrgUserService.asmx email参数 SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Th26H1lclmsG-gsJOkSdtM5fWHkDjyl7Es5InVc_TkJi5Qi9dHn15_VQV0v1NN_pPMy-zoRrhqRoOjXcx3r_Bnk9pLuSI9_-7W2Cd_hkvnGojC3hc_YF62qFx1-UwyN9ILpQnKwsTKuV) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,两高一弱
- **影响产品**：广联达OA
- **收录日期**：2024-08-02
- **PoC 状态**：Not yet public

## 描述

广联达OA是一款为企业提供综合办公解决方案的软件。它集成了多种功能，包括文档管理、流程审批、任务分配等，旨在提高企业内部的工作效率和协作能力。同时，广联达OA还注重安全性，通过多种措施保护企业数据和信息的安全。使用广联达OA，企业可以更加高效、便捷地处理日常办公任务，提升整体运营效率。&nbsp;广联达 Linkworks办公OA&nbsp;EmailAccountOrgUserService.asmx接口存在SQL注入漏洞，发送请求包后可以获取数据库中的敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/2302186.html
- https://cn-sec.com/archives/4099643.html
- https://deded.de/archives/49c0f723-b899-423c-a688-88bdf106a93e
- https://blog.csdn.net/weixin_43567873/article/details/136523515
- https://cn-sec.com/archives/3256941.html
- https://cn-sec.com/archives/3361417.html
- https://github.com/OracleNep/GlodonScan
- https://github.com/0day404/HV-2024-POC/blob/main/%E5%B9%BF%E8%81%94%E8%BE%BEoa%20sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E%20.md
